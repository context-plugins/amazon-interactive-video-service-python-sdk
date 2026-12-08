from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_amazon_interactive_video_service_operations_api(self, path: str) -> UrlTemplate:
        return self.config.default_amazon_interactive_video_service_operations_api.resolve(path)

    def tertiary(self, path: str) -> UrlTemplate:
        return self.config.tertiary.resolve(path)
