from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from tenacity import retry, stop_after_attempt, wait_fixed


@dataclass(frozen=True)
class SmsSendResult:
    provider_message_id: str | None = None
    raw: dict[str, Any] | None = None


class SmsAdapter:
    """短信发送适配器（skills/integration/02-sms-adapter.md）。

    - HTTP API
    - 支持模板变量
    - 失败可重试
    """

    def __init__(self, *, base_url: str, api_key: str | None = None) -> None:
        self._base_url = base_url
        self._api_key = api_key

    @retry(stop=stop_after_attempt(3), wait=wait_fixed(1))
    async def send(self, *, phone: str, template_code: str, variables: dict[str, Any]) -> SmsSendResult:
        # 骨架阶段不调用真实第三方，仅保留接口形态
        _ = (phone, template_code, variables)
        # 这里用 httpx 作为实现建议：
        # async with httpx.AsyncClient() as client:
        #     resp = await client.post(...)
        return SmsSendResult(provider_message_id="todo")

