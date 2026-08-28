"""네이버 블로그 / 티스토리용 완성 초안 생성.

두 플랫폼은 공식 글쓰기 API가 없다 (티스토리 API는 2024-02 종료,
네이버는 블로그 글쓰기 API 미제공). 브라우저 자동화는 약관 위반 +
저품질 분류 위험이 커서, 대신 "복붙만 하면 되는" 완성 HTML 초안을 만든다.

생성 파일을 브라우저로 열어 본문 영역을 전체 복사 -> 에디터에 붙여넣기 -> 발행.
서식(소제목/굵게/인용구)이 그대로 유지된다.
"""
from datetime import datetime

from ..config import DRAFTS_DIR

_TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  body {{ max-width: 720px; margin: 40px auto; font-family: sans-serif; line-height: 1.7; }}
  .meta {{ background: #f5f5f5; padding: 16px; border-radius: 8px; margin-bottom: 24px; }}
  .meta code {{ background: #e8e8e8; padding: 2px 6px; border-radius: 4px; }}
  h2 {{ margin-top: 1.6em; }}
  blockquote {{ border-left: 4px solid #ccc; margin-left: 0; padding-left: 16px; color: #555; }}
</style>
</head>
<body>
<div class="meta">
  <strong>📋 {platform_label} 발행용 초안</strong> — {created}<br>
  ① 제목 복사: <code>{title}</code><br>
  ② 아래 가로선부터 본문 끝까지 드래그 복사 → 에디터에 붙여넣기<br>
  ③ 태그: <code>{tags}</code><br>
  (이 회색 박스는 복사하지 마세요)
</div>
<hr>
<h1>{title}</h1>
{html}
</body>
</html>
"""

_LABELS = {"naver_blog": "네이버 블로그", "tistory": "티스토리"}


def _write_draft(platform: str, payload: dict) -> str:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = DRAFTS_DIR / f"{platform}_{stamp}.html"
    path.write_text(
        _TEMPLATE.format(
            platform_label=_LABELS[platform],
            created=datetime.now().strftime("%Y-%m-%d %H:%M"),
            title=payload["title"],
            tags=", ".join(payload.get("tags", [])),
            html=payload["html"],
        ),
        encoding="utf-8",
    )
    print(f"  초안 생성 완료 → {path}")
    print("  브라우저로 열어 복사 → 블로그 에디터에 붙여넣기 → 발행하세요.")
    return f"draft={path}"


def publish_naver(payload: dict) -> str:
    return _write_draft("naver_blog", payload)


def publish_tistory(payload: dict) -> str:
    return _write_draft("tistory", payload)
