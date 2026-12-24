"""Read-only checks for a project knowledge base."""
import argparse
from datetime import date
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
STATES = {"active": "open", "on-hold": "on-hold", "archive": "closed"}
TASK = re.compile(r"task-(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md")
LINK = re.compile(r"\]\(<?([^>\s)]+)>?(?:\s+[\"'][^)]*[\"'])?\)")
BUNDLES = ("artifacts/evidence", "artifacts/reports", "local/diagnostics", "local/fixtures")


def documents(root):
    for area in ("knowledge", "runbooks"):
        for path in sorted((root / area).rglob("*.md")):
            if path.name != "README.md" and not path.is_symlink():
                yield path


def field(content, name):
    match = re.search(r"^- " + re.escape(name) + r":[ \t]*(.*)$", content, re.M)
    return match[1].strip() if match else ""


def calendar_day(value):
    try:
        day = date.fromisoformat(value)
    except ValueError:
        return None
    return day if day.isoformat() == value and day <= date.today() else None


def freshness(root, limit):
    stale = invalid = checked = 0
    for path in documents(root):
        checked += 1
        reviewed = calendar_day(field(path.read_text(), "Last Reviewed"))
        name = path.relative_to(root)
        if not reviewed:
            invalid += 1
            print(f"INVALID  {name} (missing, invalid or future review date)")
            continue
        age = (date.today() - reviewed).days
        if age > limit:
            stale += 1
            print(f"STALE    {name} ({age} days, limit {limit})")
        else:
            print(f"CURRENT  {name} ({age} days)")
    print(f"Checked {checked} maintained documents: {stale} stale, {invalid} invalid.")
    return bool(stale or invalid or not checked)


def prose(content):
    fence = None
    for line in content.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1]
            elif line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif fence is None:
            yield re.sub(r"`[^`]*`", "", line)


def anchors(path):
    result = set()
    for line in path.read_text().splitlines():
        if not re.match(r"^#{1,6} ", line):
            continue
        title = line.lstrip("# ").strip().lower()
        slug = re.sub(r"[^\w -]", "", title).replace(" ", "-")
        candidate = slug
        count = 0
        while candidate in result:
            count += 1
            candidate = f"{slug}-{count}"
        result.add(candidate)
    return result


def check_links(root, path, content):
    name = path.relative_to(root)
    durable = name.parts[0] != "tasks"
    for line in prose(content):
        for link in LINK.findall(line):
            try:
                url = urlsplit(link)
            except ValueError:
                yield f"{name}: malformed link: {link}"
                continue
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if root not in target.parents and target != root:
                yield f"{name}: link outside KB: {link}"
            elif not target.exists():
                yield f"{name}: missing link target: {link}"
            elif durable and target.is_relative_to(root / "tasks") and TASK.fullmatch(target.name):
                yield f"{name}: replace temporary task link with a durable source: {link}"
            elif url.fragment and target.suffix == ".md" and unquote(url.fragment) not in anchors(target):
                yield f"{name}: missing heading: {link}"


def check_tasks(root):
    live = {}
    for path in sorted((root / "tasks").rglob("*.md")):
        if path.name == "README.md":
            continue
        name = path.relative_to(root)
        if path.is_symlink():
            yield f"{name}: task must be a regular file"
            continue
        match = TASK.fullmatch(path.name)
        state = STATES.get(path.parent.name)
        if not match or len(name.parts) != 3 or not state or not calendar_day(match[1]):
            yield f"{name}: invalid task path or date"
            continue
        content = path.read_text()
        status = content.partition("## Status\n")[2].split("\n## ", 1)[0]
        if re.findall(r"^- state: (.*)$", status, re.M) != [state]:
            yield f"{name}: expected state {state}"
        updated = calendar_day(field(status, "last updated"))
        if not updated or updated < calendar_day(match[1]):
            yield f"{name}: invalid last updated date"
        for heading in ("Latest State", "Verification", "Continuation Handoff"):
            if f"## {heading}" not in content.splitlines():
                yield f"{name}: missing {heading}"
        handoff = content.partition("## Continuation Handoff\n")[2].split("\n## ", 1)[0]
        if state == "closed":
            verification = content.partition("## Verification\n")[2].split("\n## ", 1)[0]
            has_result = any(line.strip() and not line.endswith(":") and not line.startswith("|")
                             for line in verification.splitlines())
            if not has_result and not field(handoff, "completed work"):
                yield f"{name}: record verification or completed work before archiving"
            continue
        slug = match[2]
        if slug in live:
            yield f"{name}: duplicate workstream with {live[slug]}"
        live[slug] = name
        if state == "on-hold" and not field(handoff, "resume condition"):
            yield f"{name}: missing resume condition"


def maintained_files(root):
    for area in ("knowledge", "runbooks", "tasks", "templates", "scripts", "intake",
                 "skills", "examples", "prompts", "bootstrap", "evaluations"):
        yield from (root / area).rglob("*.md")
    yield from root.glob("*.md")
    for area in ("local", "artifacts"):
        index = root / area / "README.md"
        if index.is_file():
            yield index


def check_instructions(root):
    canonical = root / "AGENTS.md"
    if canonical.is_file() and "index.md" not in canonical.read_text():
        yield "AGENTS.md: route to index.md so adapters can use a single entry point"
    for name in ("CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"):
        adapter = root / name
        if not adapter.is_file():
            continue
        if adapter.is_symlink():
            if adapter.resolve() != canonical.resolve():
                yield f"{name}: link directly to AGENTS.md"
            continue
        # Accept standalone imports and prose pointers, ignoring fenced examples.
        lines = prose(adapter.read_text().replace("`AGENTS.md`", "AGENTS.md"))
        pointer = r"(?<![\w./-])(?:\.\./|\./)?AGENTS\.md(?![\w/-])"
        found = False
        for line in lines:
            for match in re.finditer(pointer, line):
                route = match.group()
                if route == "AGENTS.md" or (adapter.parent / route).resolve() == canonical:
                    found = True
        if not found or not canonical.is_file():
            yield f"{name}: import or point to AGENTS.md"


def validate(root):
    yield from check_instructions(root)
    for path in documents(root):
        content = path.read_text()
        headings = ["Metadata"]
        if path.is_relative_to(root / "runbooks"):
            headings.append("Validation")
        for heading in headings:
            if f"## {heading}" not in content.splitlines():
                yield f"{path.relative_to(root)}: missing {heading}"
        for label in ("Last Reviewed", "Sources", "Confidence", "Review When"):
            if not field(content, label):
                yield f"{path.relative_to(root)}: missing {label}"
    yield from check_tasks(root)
    for base in BUNDLES:
        area = root / base
        if area.is_symlink():
            yield f"{base}: expected a local directory"
            continue
        for item in area.glob("*"):
            if item.name == "README.md" and item.is_file() and not item.is_symlink():
                continue
            if item.is_symlink() or not item.is_dir():
                yield f"{item.relative_to(root)}: use a task-owned directory"
    for path in maintained_files(root):
        if path.is_symlink():
            continue
        content = path.read_text()
        yield from check_links(root, path, content)
        if path.relative_to(root).parts[0] != "tasks":
            for line in content.splitlines():
                if re.search(r"tasks/(active|on-hold|archive)/task-\d{4}-\d{2}-\d{2}-[^/ ]+\.md", line):
                    yield f"{path.relative_to(root)}: durable reference to a temporary task"


def retention(root, limit):
    """List review candidates without deleting files or following symlinks."""
    print(f"Retention review (dry run, archives older than {limit} days)")
    protected = []
    expired = {}
    reports = (root / "artifacts/reports").rglob("*.md")
    for path in [*maintained_files(root), *reports]:
        if path.is_symlink():
            continue
        content = path.read_text()
        if path.parent == root / "tasks/archive" and TASK.fullmatch(path.name):
            updated = calendar_day(field(content, "last updated"))
            if updated and field(content, "state") == "closed" and (date.today() - updated).days > limit:
                expired[path] = content
                continue
        protected.append(content)

    # A retained archive may itself point to another archive.
    while expired:
        referenced = [path for path in expired if any(path.name in text for text in protected)]
        if not referenced:
            break
        for path in referenced:
            print("REFERENCED", path.relative_to(root))
            protected.append(expired.pop(path))
    for path in expired:
        print("REVIEW archive", path.relative_to(root))
    for base in BUNDLES:
        if (root / base).is_symlink():
            continue
        for folder in sorted((root / base).glob("*")):
            if folder.is_symlink() or not folder.is_dir():
                continue
            name = folder.relative_to(root).as_posix()
            if not any(name + "/" in text or name + "`" in text for text in protected):
                print("CHECK ownership and references", name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("validate", "freshness", "retention"))
    parser.add_argument("--max-age-days", type=int, default=90)
    args = parser.parse_args()
    if args.max_age_days < 0:
        parser.error("age must be non-negative")
    if args.action == "freshness":
        return freshness(ROOT, args.max_age_days)
    if args.action == "retention":
        retention(ROOT, args.max_age_days)
        return 0
    errors = list(validate(ROOT))
    for error in errors:
        print("FAIL:", error)
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
