from __future__ import annotations

import pytest
from starlette.types import Message, Receive, Scope, Send
from stayza.config import Settings
from stayza.leads.body_limit import PublicLeadBodyLimitMiddleware


@pytest.mark.unit
@pytest.mark.asyncio
async def test_disconnected_lead_body_never_reaches_the_application() -> None:
    called = False
    sent: list[Message] = []

    async def application(_scope: Scope, _receive: Receive, _send: Send) -> None:
        nonlocal called
        called = True

    middleware = PublicLeadBodyLimitMiddleware(
        application,
        Settings(),
    )

    async def receive() -> Message:
        return {"type": "http.disconnect"}

    async def send(message: Message) -> None:
        sent.append(message)

    await middleware(
        {
            "type": "http",
            "method": "POST",
            "path": "/api/v1/public/leads",
            "headers": [],
        },
        receive,
        send,
    )

    assert called is False
    assert sent == []
