"""MCP를 쓰는 챗봇. MCP 서버에 연결해 도구 목록을 받고, AI가 고른 도구를 서버에서 실행한다."""

import asyncio
import getpass
import json
import os
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from openai import AsyncOpenAI

SERVER = Path(__file__).resolve().parent.parent / "mcp_server" / "server.py"
BASE_URL = os.getenv("AI_BASE_URL", "https://hackathon.jitda.io/llm/v1")
MODEL = os.getenv("AI_MODEL", "jitda-chat")
RULES = "너는 프로젝트를 돕는 팀원이다. 프로젝트에 대한 것은 도구로 찾아보고, 없으면 없다고 답한다. 한국어로 짧게 답한다."


async def ask(ai: AsyncOpenAI, mcp: Client, tools: list[dict], messages: list[dict]) -> str:
    """AI에게 대화와 도구 목록을 보낸다. AI가 도구를 고르면 MCP 서버에서 실행하고 다시 묻는다."""
    for _ in range(5):
        response = await ai.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, reasoning_effort="none"
        )
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        if not message.tool_calls:
            return message.content or ""
        for call in message.tool_calls:
            print(f"  [도구] {call.function.name} {call.function.arguments}")
            result = await mcp.call_tool(call.function.name, json.loads(call.function.arguments or "{}"))
            text = "\n".join(part.text for part in result.content if part.type == "text")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": text or "결과 없음"})
    return "도구를 다섯 번 넘게 불러서 멈췄습니다."


async def main() -> None:
    key = os.getenv("AI_API_KEY") or getpass.getpass("AI 키 (화면에 안 보임): ").strip()
    ai = AsyncOpenAI(base_url=BASE_URL, api_key=key)

    # 1. MCP 서버를 켜고 연결한다
    async with Client(StdioServerParameters(command=sys.executable, args=[str(SERVER)])) as mcp:
        # 2. 서버에 어떤 도구가 있는지 물어보고, AI가 읽는 모양으로 바꾼다
        listed = await mcp.list_tools()
        tools = [
            {
                "type": "function",
                "function": {"name": tool.name, "description": tool.description, "parameters": tool.input_schema},
            }
            for tool in listed.tools
        ]
        print("연결된 도구:", ", ".join(tool.name for tool in listed.tools))
        print("질문을 입력하세요. 그냥 Enter를 누르면 끝납니다.\n")

        # 3. 질문을 받아 AI에게 묻는다
        messages: list[dict] = [{"role": "system", "content": RULES}]
        while question := input("나: ").strip():
            messages.append({"role": "user", "content": question})
            print(f"AI: {await ask(ai, mcp, tools, messages)}\n")


if __name__ == "__main__":
    asyncio.run(main())
