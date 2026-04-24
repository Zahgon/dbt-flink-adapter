from typing import Dict
from flink.sqlgateway.operation import SqlGatewayOperation
from flink.sqlgateway.session import SqlGatewaySession
from flink.sqlgateway.config import SqlGatewayConfig


class FlinkSqlGatewayClient:
    @staticmethod
    def create_session(host: str, port: int, session_name: str) -> SqlGatewaySession:
        pass

    @staticmethod
    def execute_statement(
        session: SqlGatewaySession, sql: str, execution_config: Dict[str, str] = None
    ) -> SqlGatewayOperation:
        pass
