# 🤖 Marketing Automation Bot

인스타그램 · 쓰레드 · 유튜브 · 네이버 블로그 · 티스토리용 콘텐츠를
**AI가 자동 생성하고, 자동 업로드**하는 개인 마케팅 자동화 시스템.

> 📖 **처음이라면 [PLAYBOOK.md](./PLAYBOOK.md)부터 읽으세요.**
> 필요한 AI 목록, API 키 발급 방법, 플랫폼별 연동 절차가 전부 정리되어 있습니다.

## 어떻게 돌아가나

```
[주제 큐 (config.yaml)]
        │
        ▼
[콘텐츠 생성기] ── Claude API로 플랫폼별 맞춤 글/캡션/스크립트 생성
        │
        ▼
[콘텐츠 큐 (SQLite)] ── 생성된 콘텐츠 저장, 발행 이력 관리
        │
        ▼
[스케줄러] ── 설정된 시간에 자동 실행
        │
        ├─▶ Instagram  (공식 Graph API로 자동 발행)
        ├─▶ Threads    (공식 Threads API로 자동 발행)
        ├─▶ YouTube    (Data API v3로 영상 업로드)
        ├─▶ 네이버 블로그 (완성 초안 생성 → 복붙 발행)
        └─▶ 티스토리     (완성 초안 생성 → 복붙 발행)
```

## 빠른 시작

```bash
# 1. 의존성 설치
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. 환경 변수 설정 (PLAYBOOK.md 보고 키 발급 후)
cp .env.example .env
# .env 파일을 열어 발급받은 키 입력

# 3. config.yaml에서 브랜드 톤/주제 설정

# 4. 콘텐츠 생성 테스트 (발행 안 함, 미리보기만)
python -m src.main generate --topic "AI 자동화로 부업 시작하기"

# 5. 특정 플랫폼에 발행
python -m src.main publish --platform threads

# 6. 전체 자동 모드 (스케줄러 시작 — 알아서 돌아감)
python -m src.main run
```

## 명령어

| 명령 | 설명 |
|---|---|
| `generate --topic "..."` | 주제로 전 플랫폼 콘텐츠 생성 후 큐에 저장 |
| `generate --auto` | config.yaml의 주제 풀에서 자동 선택해 생성 |
| `queue` | 대기 중인 콘텐츠 큐 확인 |
| `publish --platform <이름>` | 큐에서 꺼내 해당 플랫폼에 발행 |
| `publish --all` | 발행 가능한 모든 플랫폼에 발행 |
| `run` | 스케줄러 시작 (완전 자동 모드) |
| `history` | 발행 이력 확인 |

## 디렉터리 구조

```
├── PLAYBOOK.md          ← API 키 발급 + 연동 가이드 (필독)
├── config.yaml          ← 브랜드 톤, 주제 풀, 발행 스케줄
├── .env.example         ← 필요한 환경 변수 목록
├── src/
│   ├── main.py          ← CLI 진입점
│   ├── config.py        ← 설정 로더
│   ├── storage.py       ← SQLite 콘텐츠 큐 / 이력
│   ├── scheduler.py     ← 자동 실행 스케줄러
│   ├── generator/       ← AI 콘텐츠 생성 (Claude API)
│   └── publishers/      ← 플랫폼별 발행 모듈
└── output/drafts/       ← 네이버/티스토리용 완성 초안 저장 위치
```

## ⚠️ 시작 전 꼭 알아야 할 것

- **네이버 블로그·티스토리는 공식 글쓰기 API가 없습니다** (티스토리 API는 2024년 2월 종료).
  이 시스템은 "붙여넣기만 하면 되는 완성 초안"을 자동 생성하는 방식으로 대응합니다. 상세한 이유와 대안은 PLAYBOOK 참고.
- Instagram/Threads 자동 발행에는 **비즈니스/크리에이터 계정**이 필요합니다.
- 각 플랫폼 이용약관을 지키는 범위에서 사용하세요. 스팸성 대량 발행은 계정 정지 사유입니다.
