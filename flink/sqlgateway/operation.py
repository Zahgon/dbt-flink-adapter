from dataclasses import dataclass
import json
from typing import Optional, Dict
import requests
from flink.sqlgateway.result_parser import SqlGatewayResult, SqlGatewayResultParser
from flink.sqlgateway.session import SqlGatewaySession


@dataclass
class SqlGatewayOperation:
    session: SqlGatewaySession
    operation_handle: str

    def __init__(self, session: SqlGatewaySession, operation_handle: str):
        self.session = session
        self.operation_handle = operation_handle

    @staticmethod
    def execute_statement(
        session: SqlGatewaySession, sql: str, execution_config: Dict[str, str] = None
    ) -> "SqlGatewayOperation":
        pass

    def statement_endpoint_url(self) -> str:
        pass

    def get_status(self) -> str:
        pass

    def cancel(self) -> str:
        pass

    def close(self) -> str:
        pass

    def get_result(self, next_page: Optional[str] = None) -> SqlGatewayResult:
        pass
