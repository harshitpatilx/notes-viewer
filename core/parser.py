from pathlib import Path


def parse_filename(filepath: Path):
    
    filename = filepath.stem

    if "-" not in filename:
        return None

    code, topic = filename.split("-", 1)

    topic = topic.replace("-", " ")

    return {
        "code": code,
        "topic": topic,
    }