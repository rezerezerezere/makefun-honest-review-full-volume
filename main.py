import os
from pathlib import Path


def main():
    line = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()
    assert line, "line.txt must not be empty"
    assert "\n" not in line, "line.txt must contain exactly one line"
    assert len(line) <= 180, "line exceeds the 180 character cap"
    assert "arrived as charcoal" in line
    assert "honest review at full volume" in line
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
