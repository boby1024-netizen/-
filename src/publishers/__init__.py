from . import drafts, instagram, threads, youtube

# 플랫폼 이름 -> 발행 함수 매핑
PUBLISHERS = {
    "threads": threads.publish,
    "instagram": instagram.publish,
    "youtube": youtube.publish,
    "naver_blog": drafts.publish_naver,
    "tistory": drafts.publish_tistory,
}
