#!/usr/bin/env python3
"""Record the PR that added each unreleased Changie fragment as its `PR` custom value.

The number comes from the "(#123)" that GitHub appends to squash commit titles.
"""

from pathlib import Path
import re
import subprocess


def git(*args):
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, encoding="utf-8"
    ).stdout.strip()


def add_pr(fragment, number):
    section = re.search(r"^custom:[ \t]*\n((?:[ \t]+.*\n?)+)", fragment, re.MULTILINE)
    if section:
        entries = section[1]
        if re.search(r"^[ \t]+PR[ \t]*:", entries, re.MULTILINE):
            return fragment
        indent = re.match(r"[ \t]+", entries)[0]
        start = section.start(1)
        return f'{fragment[:start]}{indent}PR: "{number}"\n{fragment[start:]}'
    if re.search(r"^custom:", fragment, re.MULTILINE):
        return fragment
    return f'{fragment.rstrip()}\ncustom:\n  PR: "{number}"\n'


def fragment_directory():
    config = Path(".changie.yaml").read_text(encoding="utf-8")

    def setting(key, default):
        match = re.search(rf"^{key}:[ \t]*[\"']?([^\"'#\n]+)", config, re.MULTILINE)
        return match[1].strip() if match else default

    return Path(setting("changesDir", ".changes"), setting("unreleasedDir", "unreleased"))


def main():
    # At a shallow boundary, Git reports every file as added by that commit.
    if git("rev-parse", "--is-shallow-repository") == "true":
        raise SystemExit("PR lookup needs full history: check out with fetch-depth: 0")
    for path in sorted(fragment_directory().glob("*.yaml")):
        title = git("log", "-1", "--diff-filter=A", "--format=%s", "--", str(path))
        match = re.search(r"\(#(\d+)\)$", title)
        if match:
            text = path.read_text(encoding="utf-8")
            path.write_text(add_pr(text, match[1]), encoding="utf-8")
        print(f"{path.name}: {'#' + match[1] if match else 'no PR found'}")


if __name__ == "__main__":
    main()
