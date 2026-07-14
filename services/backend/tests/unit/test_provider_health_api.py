from __future__ import annotations

import httpx
import pytest
from stayza.main import create_app


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider_health_is_explicitly_simulated() -> None:
    transport = httpx.ASGITransport(app=create_app())
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health/providers")

    assert response.status_code == 200
    assert response.json() == {
        "mode": "simulated",
        "status": "up",
        "providers": [
            "telephony",
            "stt",
            "tts",
            "llm",
            "whatsapp",
            "email",
            "sms",
            "guest_payment",
            "platform_billing",
            "object_storage",
            "n8n_callback",
        ],
    }
