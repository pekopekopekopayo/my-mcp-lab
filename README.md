# 나는 MCP를 이렇게 만들었다

MCP 서버와, 그 서버를 쓰는 코드를 하나씩 만들어 본 예시입니다. 살펴보고 **자기 주제로 자유롭게** 만들어 보세요.

| 폴더 | 하는 일 |
|---|---|
| `mcp_server/` | **도구를 가진 쪽.** 프로젝트에서 정한 것을 저장하고 찾는 도구 두 개 |
| `mcp_client/` | **도구를 쓰는 쪽.** 서버에 연결해서 AI가 도구를 쓰게 하는 챗봇 |

```
나 → mcp_client/chat.py ⇄ AI (어떤 도구를 쓸지 고름)
            ⇅ MCP
     mcp_server/server.py (도구를 실행함) → memory.db
```

서버는 하나인데 쓰는 쪽은 여럿일 수 있습니다. 같은 서버를 **내 챗봇에서도, Claude Code에서도** 그대로 씁니다. 이것이 MCP로 만드는 이유입니다.

## 써 보기

파이썬 3.10 이상이 필요합니다.

macOS

```bash
git clone https://github.com/pekopekopekopayo/my-mcp-lab
cd my-mcp-lab
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Windows (PowerShell)

```powershell
git clone https://github.com/pekopekopekopayo/my-mcp-lab
cd my-mcp-lab
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

### 1. 내 챗봇에서 쓰기

```bash
.venv/bin/python mcp_client/chat.py
```

```powershell
.venv\Scripts\python mcp_client\chat.py
```

짓다 AI 키를 붙여넣고 물어봅니다. 키는 화면에 보이지 않고, 파일에도 저장하지 않습니다.

- "우리 앱 이름이 뭐야?" → **다시장터**
- "판매자 평점은 별 다섯 개로 하기로 했어. 저장해 줘"
- 챗봇을 **껐다 켜고** "평점은 어떻게 하기로 했지?"

### 2. Claude Code에서 쓰기

```bash
claude mcp add --scope user project-memory -- "$PWD/.venv/bin/python" "$PWD/mcp_server/server.py"
```

```powershell
claude mcp add --scope user project-memory -- "$PWD\.venv\Scripts\python.exe" "$PWD\mcp_server\server.py"
```

Claude Code를 껐다 켜고 `/mcp`에서 `project-memory`를 확인한 뒤 "평점은 어떻게 하기로 했지? 프로젝트 기억에서 찾아 줘"라고 물어봅니다. 챗봇에서 저장한 것을 Claude Code도 찾습니다.

## 코드에서 볼 곳

- `mcp_server/server.py`의 `@server.tool()`: 이것이 붙은 함수가 도구가 됩니다.
- 함수 바로 아래 따옴표 세 개 안의 글: AI는 코드가 아니라 **이 설명을 보고** 도구를 고릅니다.
- `mcp_client/chat.py`의 `list_tools()`: 서버에 어떤 도구가 있는지 물어봅니다.
- `mcp_client/chat.py`의 `call_tool()`: AI가 고른 도구를 서버에서 실행합니다.

## 이제 내 것을 만들기

주제는 자유입니다. 기준은 하나입니다. **AI가 혼자서는 모르거나 못 하는 일인가?**

예: 과제·시험 일정, 책·영화 기록, 용돈 기록, 동아리 물품 대여, 오늘 날씨와 내 옷

1. 새 폴더를 만들어 Claude Code를 켜고, **무엇을 만들지 내 말로** 적어 부탁합니다.

   > `____`을 도와주는 MCP를 만들고 싶어. 도구는 `____`, `____` 두 개야.
   > https://github.com/pekopekopekopayo/my-mcp-lab 을 참고해서 `mcp_server`와 `mcp_client` 두 폴더로 만들어 줘.
   > 다 만들면 설치와 실행 방법을 README에 적고, 서버를 내 Claude Code에 연결해 줘.

2. Claude Code를 껐다 켜고 **새 대화**에서 물어봅니다. 도구를 쓰지 않으면 도구 설명에 **언제 쓰는지**를 더 적습니다.
3. 내 GitHub에 올립니다.

   > 새 공개 저장소를 만들어서 올려 줘. 키, 비밀번호, 개인정보와 `*.db` 파일은 올리지 마.

4. 회고 보드에 **무엇을 만들었는지**와 **저장소 주소**를 적습니다.

## 막혔을 때

- **도구가 안 보임**: 서버 코드를 고친 뒤에는 Claude Code나 챗봇을 껐다 켭니다.
- **서버 연결 실패**: 서버 코드에 `print()`가 있으면 끊깁니다. `.venv` 안의 파이썬으로 연결했는지도 봅니다.
- **`mcp.server.fastmcp` 없음 오류**: 인터넷 예제는 예전 버전이 많습니다. 여기서는 `from mcp.server.mcpserver import MCPServer`를 씁니다.
- **Claude가 도구 대신 자기 메모에 적음**: "프로젝트 기억에 저장해 줘"처럼 도구를 짚어서 말합니다.
- **연결 끊기**: `claude mcp remove --scope user project-memory`

기록 200개(`mcp_server/records.jsonl`)는 모두 지어낸 것입니다.
