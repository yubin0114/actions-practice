# math_story.py


def math_story(name: str, x: int, y: int) -> str:
    """
    학생들이 각자 '재밌는 수학 스토리'를 만드는 함수.
    조건:
    1. name, x, y를 이용해 문자열을 생성
    2. 길이는 최소 10자 이상
    3. 공백 앞뒤 없는 문자열이어야 함
    """
    story = (
        f"{name}는 버그 {x}개를 고쳤더니 "
        f"새로운 버그 {y}개가 생겼다. "
        f"총 {x + y}개의 버그와 함께 밤을 새웠다."
    )
    return story.strip()
