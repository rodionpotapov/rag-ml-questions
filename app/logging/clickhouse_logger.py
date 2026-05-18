import json
from datetime import datetime

from clickhouse_connect import get_client


class ClickHouseLogger:
    def __init__(self, host, port, database, username="default", password=""):
        self.host = host
        self.port = port
        self.database = database
        self.client = get_client(
            host=self.host,
            port=self.port,
            database=self.database,
            username=username,
            password=password,
        )

    def log(self, question, answer, sources, latency_ms, status, error):
        
        sources_json = json.dumps(sources,ensure_ascii=False)
        self.client.insert(
        "rag_logs",
        [[
            datetime.now(),
            question,
            answer,
            sources_json,
            latency_ms,
            status,
            error,
        ]],
        column_names=[
            "timestamp",
            "question",
            "answer",
            "sources",
            "latency_ms",
            "status",
            "error",
        ],
    )