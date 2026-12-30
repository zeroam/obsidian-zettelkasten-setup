#!/usr/bin/env python3
"""볼트의 노트를 읽기만 하며 끊어진 링크와 빠진 칸을 찾는다."""
import argparse
import os
import posixpath
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

DEFAULT_VAULT = Path(__file__).resolve().parents[4]
CHECKED_FOLDERS = ("00_Inbox", "01_Notes", "02_PARA/01_Projects", "02_PARA/02_Areas", "02_PARA/03_Resources")
UNREAD_FOLDERS = {"private", "Excalidraw"}
SHOWN_NOTES = 25
PROJECT_STATUSES = {"active", "pending", "on-hold", "done"}
REQUIRED_FIELDS = (
    ("00_Inbox/", {"created", "description"}),
    ("01_Notes/01_Literature/", {"type", "status", "tags", "description"}),
    ("01_Notes/02_Permanent/", {"title", "tags", "description"}),
    ("02_PARA/01_Projects/", {"status", "start_date", "description"}),
)

FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.DOTALL)
FIELD = re.compile(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$")
FENCED_CODE = re.compile(r"^(```|~~~).*?^\1", re.DOTALL | re.MULTILINE)
INLINE_CODE = re.compile(r"`[^`\n]*`")
WIKILINK = re.compile(r"\[\[([^\[\]\n]+?)\]\]")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def normalized(text):
    return unicodedata.normalize("NFC", text).casefold()


def normalized_heading(text):
    return re.sub(r"\s+", " ", re.sub(r"[#|^:\[\]\\]", " ", normalized(text))).strip()


def without_code(text):
    return INLINE_CODE.sub("", FENCED_CODE.sub("", text))


def links_in(text):
    for match in WIKILINK.finditer(without_code(text)):
        target, _, heading = match.group(1).split("|", 1)[0].rstrip("\\").partition("#")
        yield target.strip(), heading.strip()


def fields_in(text):
    match = FRONTMATTER.match(text)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        field = FIELD.match(line)
        if field:
            fields[field.group(1)] = field.group(2).strip().strip("\"'")
    return fields


def aliases_in(text):
    match = FRONTMATTER.match(text)
    if not match:
        return []
    aliases, inside = [], False
    for line in match.group(1).splitlines():
        field = FIELD.match(line)
        if field:
            inside = field.group(1) == "aliases"
            if inside:
                aliases += field.group(2).strip("[] ").split(",")
        elif inside:
            aliases.append(re.sub(r"^\s*-\s*", "", line))
    return [alias.strip().strip("\"'") for alias in aliases if alias.strip().strip("\"'")]


class Vault:
    def __init__(self, root):
        self.root = root
        self.entries = []
        self.notes = {}
        self.note_paths = set()
        self.file_paths = set()
        self.paths_by_name = defaultdict(list)
        self.names_by_alias = {}
        for folder, subfolders, files in os.walk(root):
            subfolders[:] = sorted(f for f in subfolders if not f.startswith(".") and f != "node_modules")
            for name in sorted(files + subfolders):
                path = (Path(folder) / name).relative_to(root).as_posix()
                self.entries.append(path)
                if name in files:
                    self._add_file(path)

    def _add_file(self, path):
        self.file_paths.add(normalized(path))
        if not path.lower().endswith(".md"):
            self.paths_by_name[normalized(posixpath.basename(path))].append(path)
            return
        self.note_paths.add(normalized(path[:-3]))
        self.paths_by_name[normalized(posixpath.basename(path)[:-3])].append(path)
        if path.split("/", 1)[0] in UNREAD_FOLDERS:
            return
        text = (self.root / path).read_text(encoding="utf-8", errors="replace")
        self.notes[path] = text
        for alias in aliases_in(text):
            self.names_by_alias[normalized(alias)] = posixpath.basename(path)[:-3]

    def checked_notes(self):
        return ((p, t) for p, t in self.notes.items() if p.startswith(tuple(f + "/" for f in CHECKED_FOLDERS)))

    def resolve(self, target, source):
        wanted = normalized(target)
        if not target:
            return [source]
        if wanted.startswith(("./", "../")):
            wanted = posixpath.normpath(posixpath.join(normalized(posixpath.dirname(source)), wanted))
        name = wanted[:-3] if wanted.endswith(".md") else wanted
        candidates = self.paths_by_name.get(posixpath.basename(name), []) or self.paths_by_name.get(posixpath.basename(wanted), [])
        if "/" not in name:
            return candidates
        return [p for p in candidates if ("/" + normalized(p)).endswith(("/" + name, "/" + name + ".md"))]


def broken_links(vault):
    for path, text in vault.checked_notes():
        problems = []
        for target, _ in links_in(text):
            if vault.resolve(target, path):
                continue
            real_name = vault.names_by_alias.get(normalized(target))
            problems.append(f"[[{target}]]" + (f" → 별칭입니다. [[{real_name}|{target}]]로 적습니다" if real_name else ""))
        yield path, problems


def missing_headings(vault):
    for path, text in vault.checked_notes():
        problems = []
        for target, heading in links_in(text):
            found = vault.resolve(target, path)
            if not heading or heading.startswith("^") or len(found) != 1 or found[0] not in vault.notes:
                continue
            headings = {normalized_heading(h) for h in HEADING.findall(vault.notes[found[0]])}
            if normalized_heading(heading.rsplit("#", 1)[-1]) not in headings:
                problems.append(f"[[{target}#{heading}]]")
        yield path, problems


def unconnected_notes(vault):
    linked = {found for path, text in vault.notes.items() for target, _ in links_in(text) if target
              for found in vault.resolve(target, path) if found != path}
    for path, text in vault.notes.items():
        if path.startswith("01_Notes/") and path not in linked and not any(target for target, _ in links_in(text)):
            yield path, ["들어오고 나가는 링크가 없습니다"]


def missing_fields(vault):
    for path, text in vault.checked_notes():
        required = next((fields for folder, fields in REQUIRED_FIELDS if path.startswith(folder)), None)
        if required is None:
            continue
        fields = fields_in(text)
        if fields is None:
            yield path, ["frontmatter가 없습니다"]
            continue
        missing = sorted(f for f in required if f not in fields or (f == "description" and not fields[f]))
        problems = [f"비었거나 없는 칸: {', '.join(missing)}"] if missing else []
        if path.startswith("02_PARA/01_Projects/") and fields.get("status") and fields["status"] not in PROJECT_STATUSES:
            problems.append(f"모르는 status: {fields['status']}")
        yield path, problems


def split_hangul_names(vault):
    for path in vault.entries:
        name = posixpath.basename(path)
        if name != unicodedata.normalize("NFC", name):
            yield unicodedata.normalize("NFC", path), ["이름의 한글이 자모로 나뉘어 저장됐습니다. 검색에서 빠질 수 있습니다"]


CHECKS = {
    "links": ("끊어진 링크", broken_links),
    "headings": ("링크가 가리키는 제목이 없음", missing_headings),
    "orphans": ("아무 노트와도 이어지지 않은 노트", unconnected_notes),
    "fields": ("빠진 칸", missing_fields),
    "filenames": ("자모로 나뉜 파일 이름", split_hangul_names),
}


def report(title, results, limit):
    problem_count = sum(len(problems) for _, problems in results)
    print(f"\n## {title}: {problem_count}건")
    for path, problems in results[:limit]:
        print(f"- {path}")
        for problem in problems:
            print(f"  - {problem}")
    if limit is not None and len(results) > limit:
        print(f"- 그 밖에 노트 {len(results) - limit}개. --full로 모두 봅니다")
    return f"{title} {problem_count}건"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=DEFAULT_VAULT)
    parser.add_argument("--check", action="append", choices=list(CHECKS))
    parser.add_argument("--full", action="store_true")
    options = parser.parse_args()
    if not (options.vault / ".obsidian").is_dir():
        sys.exit(f"옵시디언 볼트가 아닙니다: {options.vault}")
    vault = Vault(options.vault)
    summaries = []
    for name in options.check or CHECKS:
        title, check = CHECKS[name]
        results = [(path, problems) for path, problems in check(vault) if problems]
        summaries.append(report(title, results, None if options.full else SHOWN_NOTES))
    print(f"\n노트 {len(vault.notes)}개를 읽었습니다. " + ", ".join(summaries))


if __name__ == "__main__":
    main()
