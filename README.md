# 나만의 MCP 만들기

Claude는 내 일정도, 어제 정한 것도 모릅니다. **MCP 서버**를 만들어 연결하면 Claude가 내 도구를 쓸 수 있습니다. 완성된 예시를 먼저 써 보고, 그것을 참고해 **나만의 MCP**를 만듭니다.

## 들어 있는 것

| 파일 | 내용 |
|---|---|
| `example/server.py` | 완성된 예시. 프로젝트에서 정한 것을 저장하고 찾는 MCP |
| `example/records.jsonl` | 예시가 쓰는 팀 기록 200개 (모두 지어낸 기록) |
| `my_mcp/PLAN.md` | 내 MCP 계획을 적는 곳 |
| `my_mcp/server.py` | 아직 없음. **오늘 내가 만들 파일** |

코드는 Claude Code가 씁니다. 우리는 **무엇을 만들지 정하고, 제대로 되는지 확인**합니다.

## 0. 받기와 설치

1. 이 화면 오른쪽 위의 **Fork**를 눌러 내 저장소로 복사합니다.
2. **내 저장소**의 Code 버튼에서 주소를 복사해 `git clone 주소`로 받습니다.
3. VS Code로 `my-mcp-lab` 폴더를 열고 Claude Code를 켠 뒤 이렇게 부탁합니다.

> README의 "설치 명령"대로 설치하고, 예시를 내 Claude Code에 연결해 줘.

**설치 명령**

macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
claude mcp add --scope user project-memory -- "$PWD/.venv/bin/python" "$PWD/example/server.py"
```

Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
claude mcp add --scope user project-memory -- "$PWD\.venv\Scripts\python.exe" "$PWD\example\server.py"
```

파이썬 3.10 이상이 필요합니다. Claude Code를 **껐다 켠 뒤** `/mcp`를 입력해 `project-memory`가 연결됐는지 봅니다.

## 1. 예시 써 보기

우리는 학교 중고거래 앱 「다시장터」 팀에 새로 들어온 사람입니다.

1. "우리 앱 이름이 뭐야? 프로젝트 기억에서 찾아 줘" → **다시장터**
2. "판매자 평점은 별 다섯 개로 하기로 했어. 프로젝트 기억에 저장해 줘"
3. `/clear`로 새 대화를 열고 "평점은 어떻게 하기로 했지? 프로젝트 기억에서 찾아 줘"

이제 `example/server.py`를 열어 두 가지를 찾아봅니다.

- `@server.tool()`: 이것이 붙은 함수가 Claude의 도구가 됩니다.
- 따옴표 세 개 안의 글: Claude는 코드가 아니라 **이 설명을 보고** 도구를 고릅니다.

## 2. 무엇을 만들지 정하기

기준은 하나입니다. **Claude가 혼자서는 모르거나 못 하는 일인가?**

| 만들 것 | 도구 예시 | 왜 Claude 혼자 못 하나 |
|---|---|---|
| 과제·시험 일정 | 일정 추가, 이번 주 일정 보기 | 내 일정을 모름 |
| 책·영화 기록 | 감상 저장, 취향에 맞는 것 찾기 | 내가 본 것을 모름 |
| 용돈 기록 | 쓴 돈 저장, 이번 달 합계 | 내가 쓴 돈을 모르고, 계산도 코드가 정확함 |
| 동아리 물품 대여 | 빌려주기, 돌려받기, 지금 누가 갖고 있나 | 장부를 볼 수 없음 |
| 오늘 날씨와 옷 | 날씨 가져오기, 내 옷 목록 보기 | 오늘 날씨와 내 옷을 모름 |

다른 것을 만들어도 좋습니다. 정했으면 `my_mcp/PLAN.md`를 **직접** 적습니다.

## 3. 만들기

> `my_mcp/PLAN.md`를 읽고, `example/server.py`를 참고해서 `my_mcp/server.py`를 만들어 줘. 다 만들면 내 Claude Code에 연결해 줘.

연결 명령은 아래와 같습니다. `내이름` 자리에는 계획에 적은 이름을 넣습니다.

```bash
claude mcp add --scope user 내이름 -- "$PWD/.venv/bin/python" "$PWD/my_mcp/server.py"
```

```powershell
claude mcp add --scope user 내이름 -- "$PWD\.venv\Scripts\python.exe" "$PWD\my_mcp\server.py"
```

Claude Code를 껐다 켜야 새 도구가 보입니다. 서버 코드를 고쳤을 때도 껐다 켭니다.

## 4. 확인하고 고치기

`/clear`로 **새 대화**를 열고, 계획에 적은 질문 3개를 하나씩 물어봅니다. 저장하는 MCP라면 먼저 몇 가지를 저장해 둡니다.

| 증상 | 고칠 곳 |
|---|---|
| 도구를 쓰지 않고 답함 | 도구 설명에 **언제 쓰는지** 적기 |
| 엉뚱한 도구를 고름 | 두 도구의 설명을 더 다르게 적기 |
| 도구는 썼는데 답이 틀림 | 도구가 돌려준 결과를 보고 코드 고치기 |
| 없는 것을 지어냄 | 설명에 "없으면 없다고 답한다" 적기 |

한 번에 **한 가지만** 고치고 새 대화에서 다시 물어봅니다.

## 5. 내 저장소에 올리기

> `my_mcp`에 만든 것을 커밋하고 내 GitHub 저장소에 올려 줘.

저장소는 **누구나 볼 수 있습니다.** 비밀번호, API 키, 전화번호 같은 진짜 개인정보가 코드에 없는지 먼저 봅니다. 저장한 기록(`*.db`)은 올라가지 않게 해 두었습니다.

내 저장소 주소를 회고 보드에 적습니다.

## 시간이 남으면

- 도구를 하나 더 만들기. 예: 고치기, 지우기, 합계 내기
- 다른 폴더에서 Claude Code를 열고 같은 질문을 해 보기

## 막혔을 때

- **도구가 안 보임**: Claude Code를 완전히 껐다 켜고 `/mcp` 확인
- **서버 연결 실패**: `.venv` 안의 파이썬으로 `server.py`를 실행해 오류 확인. 아무것도 안 나오고 멈춰 있으면 정상이고, `Ctrl + C`로 끔
- **Claude가 내 도구 대신 자기 메모에 적음**: "내 일정 도구로 저장해 줘"처럼 도구를 짚어서 말하기
- **예시를 처음부터 다시**: `example/memory.db`를 지우고 다시 질문

## 연결 끊기

```bash
claude mcp remove --scope user project-memory
```
