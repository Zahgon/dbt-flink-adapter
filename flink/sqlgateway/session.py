import json
import requests
from typing import Optional
from flink.sqlgateway.config import SqlGatewayConfig


class SqlGatewaySession:
    config: SqlGatewayConfig
    session_handle: Optional[str] = None

    def __init__(self, config: SqlGatewayConfig, session_handle: str):
        self.config = config
        self.session_handle = session_handle

    @staticmethod
    def create(config: SqlGatewayConfig) -> "SqlGatewaySession":
        pass

    def session_endpoint_url(self) -> str:
        pass
