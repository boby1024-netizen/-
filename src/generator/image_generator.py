"""이미지 생성 훅 (2단계 확장 지점).

인스타그램 카드뉴스 자동 생성을 붙일 자리입니다.
PLAYBOOK.md 7장 로드맵 참고 — 텍스트 파이프라인이 안정된 후 연결하세요.

연결 예정 후보:
  - Stable Diffusion API / Recraft / Ideogram (한글 텍스트 렌더링 지원 여부 확인)
  - Canva API (브랜드 템플릿 기반)
"""


def generate_card_images(slides: list[dict]) -> list[str]:
    """slides(헤드라인/본문)로 카드뉴스 이미지를 만들어 로컬 경로 리스트를 반환.

    아직 미구현: 현재는 Instagram 발행 시 이미지 URL을 직접 지정하거나
    Cloudinary에 올려둔 이미지를 사용하세요.
    """
    raise NotImplementedError(
        "이미지 자동 생성은 2단계 확장 기능입니다. PLAYBOOK.md 7장을 참고하세요."
    )
