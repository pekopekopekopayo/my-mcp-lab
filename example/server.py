"""예시: 프로젝트 기억 MCP. 프로젝트에서 정한 것을 저장하고, 새 대화에서도 찾아 준다."""

import json
import sqlite3
from datetime import date
from pathlib import Path

from mcp.server.mcpserver import MCPServer

FOLDER = Path(__file__).resolve().parent
DB = FOLDER / "memory.db"

server = MCPServer("project-memory")


def connect() -> sqlite3.Connection:
    """기억 파일을 연다. 처음 열 때는 records.jsonl의 기록 200개를 넣는다."""
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS memories (date TEXT, text TEXT)")
    if conn.execute("SELECT COUNT(*) FROM memories").fetchone()[0] == 0:
        lines = (FOLDER / "records.jsonl").read_text(encoding="utf-8").splitlines()
        conn.executemany("INSERT INTO memories VALUES (:date, :text)", [json.loads(line) for line in lines])
        conn.commit()
    return conn


@server.tool()
def save_memory(text: str) -> str:
    """프로젝트에서 새로 정한 것을 이유와 함께 한 문장으로 저장한다. 비밀번호나 키는 저장하지 않는다."""
    conn = connect()
    conn.execute("INSERT INTO memories VALUES (?, ?)", (date.today().isoformat(), text))
    conn.commit()
    conn.close()
    return "저장함"


@server.tool()
def search_memory(words: list[str]) -> list[dict]:
    """우리 프로젝트에서 전에 정한 것을 찾는다. 프로젝트에 대한 질문을 받으면 먼저 쓴다.

    words에는 찾을 낱말과 뜻이 비슷한 낱말을 함께 넣는다. 예: ["욕설", "나쁜 말", "비속어"]
    같은 주제의 결정이 여러 개면 날짜가 최신인 것을 따른다.
    결과에 답이 없으면 낱말을 바꿔 한 번 더 찾고, 그래도 없으면 정한 적이 없다고 답한다.
    """
    conn = connect()
    rows = conn.execute("SELECT date, text FROM memories ORDER BY date DESC").fetchall()
    conn.close()
    found = [{"date": day, "text": text} for day, text in rows if any(word in text for word in words if word)]
    return found[:20]


if __name__ == "__main__":
    server.run()
