from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class ValidationService(ABC):
    """校验服务抽象类（skills 约定）。

    实现侧应根据 action_code 分发到不同外部系统适配器（户籍/房产/GIS 等）。
    骨架阶段仅保留接口，不做具体 HTTP 调用。
    """

    @abstractmethod
    def run(self, *, application_id: int) -> dict[str, Any]:
        raise NotImplementedError

