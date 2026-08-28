# 📖 마케팅 자동화 플레이북

이 문서 하나로 **무엇을 발급받고, 어디에 붙여넣고, 어떻게 돌리는지** 전부 해결합니다.
순서대로 따라오면 됩니다.

---

## 0. 전체 그림 — 뭐가 자동이고 뭐가 반자동인가

| 플랫폼 | 자동화 수준 | 방식 | 이유 |
|---|---|---|---|
| **Threads** | ✅ 완전 자동 | 공식 Threads API | 2024년 공개된 공식 API, 텍스트/이미지 발행 지원 |
| **Instagram** | ✅ 완전 자동 | 공식 Instagram Graph API | 비즈니스/크리에이터 계정이면 피드·릴스 발행 가능 |
| **YouTube** | ✅ 완전 자동 | YouTube Data API v3 | 영상 파일만 준비되면 업로드·메타데이터 자동화 |
| **네이버 블로그** | 🟡 반자동 (초안 자동 생성) | HTML 완성 초안 → 복붙 | 네이버는 블로그 **글쓰기 API를 제공하지 않음** |
| **티스토리** | 🟡 반자동 (초안 자동 생성) | HTML 완성 초안 → 복붙 | 티스토리 Open API **2024년 2월 완전 종료** |

> 💡 **왜 네이버/티스토리를 셀레니움(브라우저 자동화)으로 안 하나?**
> 기술적으로는 가능하지만, 두 플랫폼 모두 약관상 자동화 도구 사용을 금지하고
> 자동 글쓰기가 감지되면 **저품질 블로그 분류·계정 정지** 위험이 큽니다.
> 특히 네이버는 어뷰징 감지가 강력해서, 애써 키운 블로그 지수가 날아갈 수 있어요.
> 그래서 이 시스템은 "글은 AI가 100% 완성, 발행 버튼만 사람이" 전략을 씁니다.
> 실제로 걸리는 시간은 글당 30초 이하입니다.

---

## 1. 필요한 AI / 서비스 목록

### 필수

| 서비스 | 용도 | 비용 (2026 기준 대략) | 발급처 |
|---|---|---|---|
| **Claude API** (Anthropic) | 글/캡션/스크립트/해시태그 생성 | 종량제. 개인 마케팅 볼륨이면 월 몇 달러 수준 | https://console.anthropic.com |
| **Meta 개발자 계정** | Instagram + Threads API | 무료 | https://developers.facebook.com |
| **Google Cloud 계정** | YouTube Data API | 무료 (기본 쿼터 내) | https://console.cloud.google.com |

### 선택 (이미지/영상까지 자동화하려면)

| 서비스 | 용도 | 비고 |
|---|---|---|
| **이미지 생성 AI** (예: Stable Diffusion API, Recraft, Ideogram) | 인스타 카드뉴스/썸네일 자동 생성 | 한글 텍스트 렌더링이 필요하면 Recraft/Ideogram 계열이 유리 |
| **Canva API** | 템플릿 기반 카드뉴스 | 브랜드 일관성 유지에 좋음 |
| **TTS** (예: Google Cloud TTS, ElevenLabs) | 유튜브 쇼츠 나레이션 | 한국어 품질은 직접 들어보고 선택 |
| **FFmpeg** (무료, 로컬) | 이미지+나레이션 → 쇼츠 영상 합성 | API 아님, 로컬 설치 |

> 처음에는 **Claude API 하나만으로 시작**하세요. 텍스트 콘텐츠(쓰레드, 블로그, 캡션)가
> 가장 효과 대비 노력이 적습니다. 이미지/영상 자동화는 텍스트 파이프라인이 안정된 후 붙이면 됩니다.

---

## 2. API 키 발급 절차 (플랫폼별)

### 2-1. Claude API (콘텐츠 생성 엔진) — 5분

1. https://console.anthropic.com 접속, 가입
2. **API Keys** 메뉴 → **Create Key**
3. 발급된 키(`sk-ant-...`)를 `.env`의 `ANTHROPIC_API_KEY`에 입력
4. 결제 수단 등록 (사용한 만큼만 과금)

```env
ANTHROPIC_API_KEY=sk-ant-api03-여기에붙여넣기
```

### 2-2. Threads API — 30분

**전제조건**: Threads 계정 (Instagram 계정과 연결되어 있으면 됨)

1. https://developers.facebook.com → **My Apps** → **Create App**
2. 앱 유형에서 **Threads API** 사용 사례 선택
3. 앱 대시보드 → **Threads API 설정** → 테스터로 본인 Threads 계정 추가
4. Threads 앱에서 (설정 → 웹사이트 권한 → 초대) 수락
5. **Access Token 발급**: 그래프 API 탐색기 또는 앱 설정에서 장기 토큰(60일) 발급
6. `.env`에 입력:

```env
THREADS_ACCESS_TOKEN=발급받은토큰
THREADS_USER_ID=본인의_threads_user_id
```

> ⏰ 장기 토큰은 60일마다 갱신 필요. 이 시스템의 `refresh_token` 명령이 자동 갱신을 지원합니다 (만료 7일 전 알림).

### 2-3. Instagram Graph API — 1시간

**전제조건 (중요)**:
- Instagram **프로페셔널 계정** (비즈니스 또는 크리에이터) — 설정에서 무료 전환
- **Facebook 페이지** 1개 (없으면 새로 만들기) + Instagram 계정과 연결

절차:
1. 위에서 만든 Meta 앱(또는 새 앱)에 **Instagram Graph API** 제품 추가
2. 앱 대시보드 → 도구 → **그래프 API 탐색기**
3. 권한 선택: `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`
4. **User Access Token** 발급 → 장기 토큰으로 교환
5. 본인 Instagram Business Account ID 확인:
   `GET /me/accounts` → 페이지 ID → `GET /{page-id}?fields=instagram_business_account`
6. `.env`에 입력:

```env
INSTAGRAM_ACCESS_TOKEN=장기토큰
INSTAGRAM_BUSINESS_ACCOUNT_ID=1784...
```

> 📌 Instagram API는 **이미지/영상이 공개 URL에 있어야** 발행됩니다.
> 이 시스템은 GitHub Pages / S3 / Cloudinary 중 하나를 이미지 호스팅으로 쓰도록 되어 있고,
> 기본값은 무료인 Cloudinary입니다 (`.env`의 `CLOUDINARY_*` 참고).

### 2-4. YouTube Data API v3 — 40분

1. https://console.cloud.google.com → 새 프로젝트 생성
2. **API 및 서비스 → 라이브러리** → "YouTube Data API v3" 검색 → 사용 설정
3. **사용자 인증 정보 → OAuth 클라이언트 ID 생성** (데스크톱 앱 유형)
4. `client_secret_xxx.json` 다운로드 → 프로젝트 루트의 `credentials/` 폴더에 저장
5. OAuth 동의 화면에서 본인 구글 계정을 **테스트 사용자**로 추가
6. 최초 1회 `python -m src.main auth youtube` 실행 → 브라우저에서 로그인 → 토큰 자동 저장

```env
YOUTUBE_CLIENT_SECRET_FILE=credentials/client_secret.json
```

> ⚠️ **알아둘 것**:
> - 기본 쿼터 10,000/일, 영상 업로드 1건 = 1,600 → **하루 최대 6개 업로드**
> - 앱이 구글 심사를 받기 전에는 업로드 영상이 **비공개로 잠길 수 있음** (테스트 사용자 모드에선 정상 동작)

### 2-5. 네이버 블로그 / 티스토리 — 발급받을 키 없음

공식 글쓰기 API가 없으므로 키가 필요 없습니다. 대신:

1. `python -m src.main publish --platform naver_blog` 실행
2. `output/drafts/` 폴더에 **제목 + 본문(서식 포함 HTML) + 태그**가 완성된 파일 생성
3. 파일을 브라우저로 열어 전체 선택 → 복사 → 블로그 에디터에 붙여넣기 → 발행

서식(제목, 소제목, 굵게, 인용구)이 그대로 유지되도록 HTML로 생성되므로, 실제 작업은 복붙 + 발행 버튼뿐입니다.

---

## 3. 설치 & 첫 실행

```bash
git clone <이 저장소>
cd <저장소>
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# .env에 위에서 발급한 키들 입력
```

**1단계 — 생성 테스트 (API 키는 Claude만 있으면 됨):**
```bash
python -m src.main generate --topic "직장인이 퇴근 후 1시간으로 만드는 부수입"
python -m src.main queue          # 생성된 콘텐츠 확인
```

**2단계 — 가장 쉬운 플랫폼부터 발행:**
```bash
python -m src.main publish --platform threads      # 완전 자동
python -m src.main publish --platform naver_blog   # 초안 생성 → 복붙
```

**3단계 — 완전 자동 모드:**
```bash
python -m src.main run
# config.yaml의 schedule 설정대로 알아서 생성 + 발행
# 서버/NAS/라즈베리파이에 올려두면 24시간 무인 운영
```

---

## 4. config.yaml 핵심 설정

```yaml
brand:
  name: "내 브랜드"
  voice: "친근하지만 전문적인, 존댓말, 이모지 적당히"
  target_audience: "자동화/부업에 관심 있는 2030 직장인"

topics:            # 주제 풀 — generate --auto가 여기서 순환 선택
  - "AI 도구로 업무 자동화하기"
  - "노코드로 만드는 사이드 프로젝트"

schedule:
  generate: "매일 06:00"     # 콘텐츠 생성 시각
  threads: "매일 08:00, 19:00"
  instagram: "매일 12:00"
```

브랜드 톤(voice)을 구체적으로 쓸수록 결과물이 "내 글"처럼 나옵니다.
잘 쓴 예: `"반말은 안 쓰고, 짧은 문장 위주, 과장 없이 실제 경험처럼, 문단마다 줄바꿈"`

---

## 5. 운영 전략 (계정 안 죽이고 오래 가는 법)

1. **볼륨 조절**: 플랫폼당 하루 1~3개가 안전선. 봇 티가 나는 대량 발행은 도달률부터 죽습니다.
2. **발행 시간 랜덤화**: 이 시스템은 설정 시각 ±15분 랜덤 지연을 기본 적용합니다. 매일 정확히 08:00:00 발행은 봇 시그니처입니다.
3. **검수 모드로 시작**: 처음 2주는 `review_mode: true`(기본값)로 두고 발행 전 내용을 확인하세요. AI가 브랜드 톤을 잘 잡는지 보고, 프롬프트를 다듬은 뒤 자동으로 전환.
4. **플랫폼별 재가공**: 같은 글 복붙이 아니라, 이 시스템처럼 주제 하나 → 플랫폼별 형식으로 변환(쓰레드는 짧게 훅 중심, 블로그는 SEO 롱폼)이 성과가 훨씬 좋습니다.
5. **네이버는 특히 조심**: 발행 간격 일정치 않게, 하루 1개 이하, 직접 쓴 글도 간간이 섞기.

---

## 6. 자주 막히는 곳 (트러블슈팅)

| 증상 | 원인 | 해결 |
|---|---|---|
| Instagram 발행 시 "media not found" | 이미지 URL이 비공개/접근 불가 | Cloudinary 업로드 확인, URL 직접 브라우저로 열어보기 |
| Threads 토큰 만료 에러 | 장기 토큰 60일 경과 | `python -m src.main auth threads-refresh` |
| YouTube 업로드가 비공개로 잠김 | 앱 미심사 상태 | OAuth 테스트 사용자에 본인 계정 추가됐는지 확인 |
| Claude API 429 에러 | 분당 요청 한도 | 시스템이 자동 재시도함. 지속되면 콘솔에서 티어 확인 |
| 생성 글 톤이 마음에 안 듦 | voice 설정이 추상적 | config.yaml의 voice를 예시 문장 포함해 구체화 |

---

## 7. 확장 로드맵

- [ ] **1단계 (지금)**: 텍스트 파이프라인 — 쓰레드/블로그/캡션 자동화
- [ ] **2단계**: 이미지 생성 붙이기 — 인스타 카드뉴스 자동 생성 (`generator/image_generator.py`에 훅 준비됨)
- [ ] **3단계**: 쇼츠 자동화 — 스크립트(완료) → TTS → FFmpeg 합성 → YouTube 업로드
- [ ] **4단계**: 성과 수집 — 각 플랫폼 인사이트 API로 조회수/도달 수집 → 잘 되는 주제로 자동 편향
- [ ] **5단계**: 댓글 대응 초안 자동 생성

한 번에 다 만들려 하지 말고, **1단계가 2주간 안정적으로 돌아간 뒤** 다음 단계로 가세요.
그게 "성실하지 못해도 굴러가는 시스템"의 핵심입니다 — 시스템이 단순할수록 안 멈춥니다.
