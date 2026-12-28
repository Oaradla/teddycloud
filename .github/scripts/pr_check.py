"""Reports what is still open in the text of a pull request: python3 pr_check.py <file>"""
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).parent.parent / "pull_request_template.md"
EXCEPTION = "exception: agreed with a maintainer"


def sections(text):
    text = re.sub(r"<!--.*?-->", "", text.replace("\r\n", "\n"), flags=re.S)
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return {title.strip(): body.strip() for title, body in zip(parts[1::2], parts[2::2])}


def is_open(point, lines):
    if point.startswith("- [ ] "):
        done = "- [x] " + point[6:]
        return not any(line.lower().startswith(done.lower()) for line in lines)
    for number, line in enumerate(lines):
        if line.startswith(point):
            following = lines[number + 1] if number + 1 < len(lines) else ""
            return not line[len(point):].strip() and not following.startswith((" ", "\t", "|", "```"))
    return True


def open_points(template, text):
    written = sections(text)
    for title, body in sections(template).items():
        answer = written.get(title, "")
        points = [line for line in body.split("\n") if line.startswith("- ")]
        lines = [line for line in answer.split("\n") if line.strip()]
        may_skip = not any(point.startswith("- [ ]") for point in points)
        if not answer:
            yield title
        elif points and not (may_skip and answer.lower().startswith("not needed")):
            for point in points:
                excepted = any(line.startswith(point) and EXCEPTION in line for line in lines)
                if is_open(point, lines) and not excepted:
                    yield title + ": " + point.lstrip("- []").rstrip(":")


def main():
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    found = list(open_points(TEMPLATE.read_text(encoding="utf-8"), text))
    for point in found:
        print("OPEN  " + point)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
