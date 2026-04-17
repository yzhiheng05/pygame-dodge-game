from pathlib import Path

DEFAULT_HIGH_SCORE = 0


def load_high_score(file_path: str) -> int:
    path = Path(file_path)
    if not path.exists():
        path.write_text(str(DEFAULT_HIGH_SCORE), encoding="utf-8")
        return DEFAULT_HIGH_SCORE
    raw_content = path.read_text(encoding="utf-8").strip()
    if raw_content == "":
        return DEFAULT_HIGH_SCORE
    try:
        return int(raw_content)
    except ValueError as exc:
        raise ValueError(f"Invalid high score content: {raw_content}") from exc


def save_high_score(file_path: str, high_score: int) -> None:
    if high_score < 0:
        raise ValueError("high_score must be greater than or equal to 0")
    path = Path(file_path)
    path.write_text(str(high_score), encoding="utf-8")
