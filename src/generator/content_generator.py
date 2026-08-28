"""Claude API로 플랫폼별 콘텐츠를 생성해 큐에 저장."""
import json

import anthropic

from .. import storage
from ..config import env
from .prompts import PLATFORM_PROMPTS, SYSTEM_TEMPLATE


def _client() -> anthropic.Anthropic:
    return anthropic.Anthropic(api_key=env("ANTHROPIC_API_KEY", required=True))


def _prompt_vars(cfg: dict, platform: str) -> dict:
    p = cfg["platforms"].get(platform, {})
    return {
        "max_length": p.get("max_length", 500),
        "hashtag_count": p.get("hashtag_count", 15),
        "min_chars": p.get("min_chars", 1500),
    }


def generate_for_platform(cfg: dict, topic: str, platform: str) -> dict:
    """한 플랫폼용 콘텐츠를 생성해 파싱된 dict를 반환."""
    system = SYSTEM_TEMPLATE.format(
        brand_name=cfg["brand"]["name"],
        voice=cfg["brand"]["voice"],
        target_audience=cfg["brand"]["target_audience"],
    )
    user = PLATFORM_PROMPTS[platform].format(topic=topic, **_prompt_vars(cfg, platform))

    try:
        message = _client().messages.create(
            model=cfg["generation"]["model"],
            max_tokens=cfg["generation"]["max_tokens"],
            system=system,
            messages=[{"role": "user", "content": user}],
        )
    except anthropic.AuthenticationError:
        raise SystemExit(
            "❌ API 키가 유효하지 않습니다.\n"
            "   .env의 ANTHROPIC_API_KEY를 확인하세요. (PLAYBOOK.md 2-1장)"
        )
    except anthropic.BadRequestError as e:
        if "credit balance" in str(e):
            raise SystemExit(
                "❌ Anthropic 크레딧 잔액이 부족합니다.\n"
                "   https://console.anthropic.com → Plans & Billing에서 크레딧을 충전하세요.\n"
                "   (최소 $5 충전이면 텍스트 콘텐츠 수백 개 생성 가능)"
            )
        raise
    # thinking 블록 등을 건너뛰고 텍스트 블록만 추출
    text = "".join(b.text for b in message.content if b.type == "text").strip()
    # 모델이 코드블록으로 감쌌을 경우 벗겨냄
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
        text = text.strip()

    # 블로그류는 긴 HTML 때문에 JSON이 잘 깨지므로 구분자 형식 사용
    if platform in ("naver_blog", "tistory"):
        return _parse_blog(text)
    return json.loads(text)


def _parse_blog(text: str) -> dict:
    """TITLE:/TAGS:/BODY: 구분자 형식 응답을 파싱."""
    title, tags, body_lines, in_body = "", [], [], False
    for line in text.splitlines():
        if in_body:
            body_lines.append(line)
        elif line.startswith("TITLE:"):
            title = line[6:].strip()
        elif line.startswith("TAGS:"):
            tags = [t.strip() for t in line[5:].split(",") if t.strip()]
        elif line.startswith("BODY:"):
            in_body = True
    if not title or not body_lines:
        raise ValueError(f"블로그 응답 파싱 실패 — 형식이 어긋났습니다:\n{text[:300]}")
    return {"title": title, "tags": tags, "html": "\n".join(body_lines).strip()}


def generate_all(cfg: dict, topic: str) -> list[tuple[str, int]]:
    """활성화된 모든 플랫폼용 콘텐츠를 생성해 큐에 넣는다."""
    results = []
    for platform in PLATFORM_PROMPTS:
        if not cfg["platforms"].get(platform, {}).get("enabled", False):
            continue
        print(f"  [{platform}] 생성 중...")
        payload = generate_for_platform(cfg, topic, platform)
        content_id = storage.enqueue(topic, platform, payload)
        results.append((platform, content_id))
        print(f"  [{platform}] 완료 (큐 #{content_id})")
    return results
