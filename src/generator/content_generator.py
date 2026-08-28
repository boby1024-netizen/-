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

    message = _client().messages.create(
        model=cfg["generation"]["model"],
        max_tokens=cfg["generation"]["max_tokens"],
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    text = message.content[0].text.strip()
    # 모델이 코드블록으로 감쌌을 경우 벗겨냄
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    return json.loads(text)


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
