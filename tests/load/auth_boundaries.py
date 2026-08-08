from __future__ import annotations

import asyncio
import json
from collections.abc import Mapping
from pathlib import Path
from typing import cast

import httpx
import pyotp

ROOT = Path(__file__).resolve().parents[2]
FIXTURE_FILE = ROOT / ".runtime/auth/local-auth-fixtures.json"
BASE_URL = "http://127.0.0.1:8000"
ORIGIN = "http://localhost:3001"
ADMIN_ORIGIN = "http://localhost:3002"
CONCURRENT_REFRESH_REQUESTS = 6
LOGIN_ATTEMPTS = 14


def load_fixture() -> tuple[Mapping[str, Mapping[str, object]], Mapping[str, Mapping[str, object]]]:
    payload = json.loads(FIXTURE_FILE.read_text(encoding="utf-8"))
    if payload.get("schema_version") != 1 or payload.get("synthetic") is not True:
        raise RuntimeError("The local authentication fixture contract is unavailable")
    return (
        cast(Mapping[str, Mapping[str, object]], payload["accounts"]),
        cast(Mapping[str, Mapping[str, object]], payload["organizations"]),
    )


async def issue_csrf(client: httpx.AsyncClient, *, origin: str = ORIGIN) -> str:
    response = await client.get("/api/v1/security/csrf", headers={"Origin": origin})
    if response.status_code != 200:
        raise AssertionError(f"CSRF bootstrap failed with HTTP {response.status_code}")
    return str(response.json()["csrf_token"])


async def mutate(
    client: httpx.AsyncClient,
    path: str,
    csrf: str,
    body: Mapping[str, object] | None = None,
    *,
    origin: str = ORIGIN,
) -> httpx.Response:
    return await client.post(
        path,
        headers={"Origin": origin, "X-CSRF-Token": csrf},
        json=body,
    )


async def owner_journey(
    accounts: Mapping[str, Mapping[str, object]],
) -> tuple[dict[str, str], str]:
    owner = accounts["owner"]
    async with httpx.AsyncClient(
        base_url=BASE_URL,
        headers={"Origin": ORIGIN},
        timeout=10,
    ) as client:
        csrf = await issue_csrf(client)
        login = await mutate(
            client,
            "/api/v1/auth/login",
            csrf,
            {
                "identifier": owner["email"],
                "password": owner["password"],
                "audience": "app",
            },
        )
        if login.status_code != 200:
            raise AssertionError(f"Synthetic owner login failed with HTTP {login.status_code}")
        session = await client.get("/api/v1/auth/session")
        organizations = await client.get("/api/v1/organizations")
        if session.status_code != 200 or organizations.status_code != 200:
            raise AssertionError("Synthetic owner protected API journey failed")
        if len(organizations.json()["items"]) != 1:
            raise AssertionError("Synthetic owner received an unexpected organization scope")
        return dict(client.cookies), str(client.cookies["stayza_csrf"])


async def concurrent_refresh(cookies: dict[str, str], csrf: str) -> None:
    clients = [
        httpx.AsyncClient(
            base_url=BASE_URL,
            cookies=cookies,
            headers={"Origin": ORIGIN},
            timeout=10,
        )
        for _ in range(CONCURRENT_REFRESH_REQUESTS)
    ]
    try:
        responses = await asyncio.gather(
            *(
                mutate(client, "/api/v1/auth/refresh", csrf, {"audience": "app"})
                for client in clients
            )
        )
        statuses = [response.status_code for response in responses]
        expected_statuses = [200, *(401 for _ in range(CONCURRENT_REFRESH_REQUESTS - 1))]
        if sorted(statuses) != expected_statuses:
            raise AssertionError(f"Bounded refresh outcomes were unsafe: {statuses}")
        denied_codes = {
            response.json()["error"]["code"]
            for response in responses
            if response.status_code == 401
        }
        if denied_codes != {"AUTH_REFRESH_REUSE_DETECTED"}:
            raise AssertionError(f"Unexpected refresh denial codes: {sorted(denied_codes)}")

        winner_index = next(
            index for index, response in enumerate(responses) if response.status_code == 200
        )
        winner_session = await clients[winner_index].get("/api/v1/auth/session")
        winner_error = (
            winner_session.json().get("error", {}).get("code")
            if winner_session.status_code == 401
            else None
        )
        if winner_session.status_code != 401 or winner_error != "AUTH_SESSION_REVOKED":
            raise AssertionError("Refresh reuse did not revoke the winning rotated session family")
    finally:
        await asyncio.gather(*(client.aclose() for client in clients))


async def bounded_login_rate_limit() -> None:
    async with httpx.AsyncClient(base_url=BASE_URL, timeout=10) as client:
        csrf = await issue_csrf(client)
        responses: list[httpx.Response] = []
        for _ in range(LOGIN_ATTEMPTS):
            response = await mutate(
                client,
                "/api/v1/auth/login",
                csrf,
                {
                    "identifier": "synthetic-unknown@local.stayza.example.com",
                    "password": "A synthetic incorrect password phrase",
                    "audience": "app",
                },
            )
            responses.append(response)
            if response.status_code == 429:
                break
    statuses = [response.status_code for response in responses]
    if 429 not in statuses or any(status not in {401, 429} for status in statuses):
        raise AssertionError(f"Bounded login rate-limit outcomes were unsafe: {statuses}")


async def admin_journey(
    accounts: Mapping[str, Mapping[str, object]],
    organizations: Mapping[str, Mapping[str, object]],
) -> None:
    admin = accounts["admin"]
    async with httpx.AsyncClient(
        base_url=BASE_URL,
        headers={"Origin": ADMIN_ORIGIN},
        timeout=10,
    ) as client:
        csrf = await issue_csrf(client, origin=ADMIN_ORIGIN)
        challenge = await mutate(
            client,
            "/api/v1/auth/mfa/challenge",
            csrf,
            {
                "identifier": admin["email"],
                "password": admin["password"],
                "audience": "admin",
            },
            origin=ADMIN_ORIGIN,
        )
        if challenge.status_code != 202:
            raise AssertionError(
                f"Synthetic admin challenge failed with HTTP {challenge.status_code}"
            )
        code = pyotp.TOTP(str(admin["totp_manual_entry_key"])).now()
        verified = await mutate(
            client,
            "/api/v1/auth/mfa/verify",
            csrf,
            {"code": code},
            origin=ADMIN_ORIGIN,
        )
        session = await client.get("/api/v1/auth/admin/session")
        if verified.status_code != 200 or session.status_code != 200:
            raise AssertionError("Synthetic admin MFA journey failed")
        if session.json()["audience"] != "admin":
            raise AssertionError("Synthetic admin received the wrong session audience")
        tenant_response = await client.get(
            f"/api/v1/organizations/{organizations['primary']['id']}/properties",
            headers={"Origin": ORIGIN},
        )
        tenant_error = (
            tenant_response.json().get("error", {}).get("code")
            if tenant_response.status_code == 401
            else None
        )
        if tenant_response.status_code != 401 or tenant_error != "AUTH_SESSION_EXPIRED":
            raise AssertionError("Admin audience crossed the tenant API audience boundary")


async def run() -> None:
    accounts, organizations = load_fixture()
    cookies, csrf = await owner_journey(accounts)
    await concurrent_refresh(cookies, csrf)
    await bounded_login_rate_limit()
    await admin_journey(accounts, organizations)
    print(
        "Milestone 1 bounded authentication acceptance passed: "
        f"refresh_requests={CONCURRENT_REFRESH_REQUESTS} "
        f"login_attempt_limit={LOGIN_ATTEMPTS}."
    )


if __name__ == "__main__":
    asyncio.run(run())
