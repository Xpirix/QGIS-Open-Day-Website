#!/usr/bin/env python3
"""Scrape the QGIS Open Day agenda pages from the QGIS GitHub wiki.

The wiki page ``QOD-Events`` lists one agenda page per monthly open day. Each
session on an agenda page becomes one Hugo topic file::

    content/events/<year>/<month>/<slug>.md

The wiki is the source of truth. Every run rebuilds the whole
``content/events`` tree, and the output is stable, so git only shows real
changes. A month page that the wiki no longer serves keeps its previous files.
Any other network error stops the run before anything is written.
"""

from __future__ import annotations

import calendar
import json
import re
import shutil
import sys
import tempfile
import unicodedata
from dataclasses import asdict, dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Iterable, Iterator

import requests

WIKI_RAW_URL = "https://raw.githubusercontent.com/wiki/qgis/QGIS/{page}.md"
WIKI_PAGE_URL = "https://github.com/qgis/QGIS/wiki/{page}"
INDEX_PAGE = "QOD-Events"
CONTENT_DIR = Path(__file__).resolve().parent.parent / "content" / "events"
USER_AGENT = "QGIS-Open-Day-Website scraper"
TIMEOUT_SECONDS = 30
MAX_SLUG_LENGTH = 80

MONTHS = {name.lower(): number for number, name in enumerate(calendar.month_name) if name}

PAGE_NAME_RE = re.compile(r"^Q(?:OD|HF)-([A-Za-z]+)-(\d{4})$")
INDEX_ROW_RE = re.compile(
    r"^\s*\|?\s*\[[^\]]*\]\(([^)\s]+)\)\s*\|\s*(\d{1,2}\.\d{1,2}\.\d{4})?"
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LABEL_RE = re.compile(r"^\*\*([^*]+?)\*\*\s*:?\s*(.*)$")
H1_DATE_RE = re.compile(r"\((\d{1,4})[-./](\d{1,2})[-./](\d{1,4})\)")
TIME_RE = re.compile(r"(\d{1,2})\s*[hH:]\s*(\d{2})")
MD_LINK_RE = re.compile(r"\[([^\]]*)\]\((\S+?)(?:\s+\"[^\"]*\")?\)")
BARE_URL_RE = re.compile(r"(?<![(\[])\bhttps?://[^\s)\]>,]+")
YOUTUBE_ID_RE = re.compile(
    r"(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|live/|embed/|shorts/))"
    r"([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])"
)
VALID_YOUTUBE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
EMAIL_RE = re.compile(
    r"(?:mailto:)?[\w.+-]+(?:@|\s*\(at\)\s*|\s*\[at\]\s*)[\w-]+(?:\.[\w-]+)+"
)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
HANDLE_RE = re.compile(r"(?<!\w)@\w[\w. -]*$")

# Titles of blank session slots copied from the agenda template.
PLACEHOLDER_TITLES = frozenset({"", "title"})

# Headings on an agenda page that are never a session.
BOILERPLATE_HEADINGS = (
    "programme overview",
    "program overview",
    "organisers",
    "organizers",
    "organisation",
    "adding more events",
    "qgis open day promotion",
    "promotion materials",
    "event promotion",
    "recordings",
    "code of conduct",
    "please add more",
    "presentations",
)

FIELD_ALIASES = {
    "time": "time",
    "duration": "duration",
    "venue": "venue",
    "video link": "venue",
    "video": "venue",
    "recording": "venue",
    "links": "venue",
    "link": "venue",
    "slides": "venue",
    "presenter": "presenters",
    "presenters": "presenters",
    "speaker": "presenters",
    "speakers": "presenters",
    "stream leader": "presenters",
    "host": "hosts",
    "hosts": "hosts",
    "description": "description",
    "abstract": "description",
    "participants": "drop",
    "wiki": "drop",
}

# These fields run until the next label or heading. The others end at a blank line.
LONG_FIELDS = {"description", "drop"}


@dataclass(frozen=True)
class EventRef:
    """One row of the QOD-Events index."""

    page: str
    year: int
    month: int
    index_date: date | None = None

    @property
    def wiki_url(self) -> str:
        return WIKI_PAGE_URL.format(page=self.page)

    @property
    def month_title(self) -> str:
        return f"{calendar.month_name[self.month]} {self.year}"


@dataclass
class Link:
    label: str
    url: str


@dataclass
class Organizer:
    """One row of the organisers table, with the contact split into handle and link."""

    name: str
    role: str = ""
    contact: str = ""
    contact_url: str = ""


@dataclass
class Session:
    """One talk or meeting on an agenda page."""

    number: int
    title: str
    time_label: str = ""
    time_url: str = ""
    hour: int | None = None
    minute: int | None = None
    duration: str = ""
    presenters: list[str] = field(default_factory=list)
    hosts: list[str] = field(default_factory=list)
    country: str = ""
    language: str = ""
    youtube_id: str = ""
    youtube_url: str = ""
    jitsi_url: str = ""
    links: list[Link] = field(default_factory=list)
    body: str = ""


@dataclass
class Event:
    """One monthly agenda page and its sessions."""

    ref: EventRef
    date: date
    sessions: list[Session]
    organizers: list[Organizer] = field(default_factory=list)


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers["User-Agent"] = USER_AGENT
    return session


def fetch_text(http: requests.Session, page: str) -> str | None:
    """Return the raw markdown of a wiki page, or None when the wiki has no such page."""
    response = http.get(WIKI_RAW_URL.format(page=page), timeout=TIMEOUT_SECONDS)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    response.encoding = "utf-8"
    return response.text


def parse_index_date(text: str | None) -> date | None:
    if not text:
        return None
    try:
        day, month, year = (int(part) for part in text.split("."))
        return date(year, month, day)
    except ValueError:
        return None


def parse_index(markdown: str) -> list[EventRef]:
    """Read the event pages listed in the QOD-Events tables, in page order."""
    refs: list[EventRef] = []
    seen: set[str] = set()
    for line in markdown.splitlines():
        match = INDEX_ROW_RE.match(line)
        if not match:
            continue
        page = match.group(1)
        name = PAGE_NAME_RE.match(page)
        if not name or page in seen:
            continue
        month = MONTHS.get(name.group(1).lower())
        if month is None:
            continue
        seen.add(page)
        refs.append(
            EventRef(
                page=page,
                year=int(name.group(2)),
                month=month,
                index_date=parse_index_date(match.group(2)),
            )
        )
    return refs


def normalise(text: str) -> str:
    """Lower case alphanumerics only, for comparing titles."""
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def strip_markdown(text: str) -> str:
    """Turn inline markdown into plain text for titles and short fields."""
    text = MD_LINK_RE.sub(r"\1", text)
    text = re.sub(r"</?[A-Za-z][^>]*>", "", text)
    text = text.replace("**", "").replace("__", "")
    return re.sub(r"\s+", " ", text).strip()


def clean_title(text: str) -> str:
    title = strip_markdown(text)
    title = re.sub(r"^topic\s*:\s*", "", title, flags=re.I)
    return title.rstrip(":").strip()


def is_boilerplate(title: str) -> bool:
    lowered = strip_markdown(title).lower()
    return any(lowered.startswith(prefix) for prefix in BOILERPLATE_HEADINGS)


def is_placeholder(title: str) -> bool:
    """Return whether a session title was never filled in on the wiki."""
    return title.strip().lower() in PLACEHOLDER_TITLES


def headings_of(lines: list[str]) -> list[tuple[int, int, str]]:
    """Return (line index, level, text) for every heading outside fenced code."""
    found: list[tuple[int, int, str]] = []
    in_fence = False
    for index, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            found.append((index, len(match.group(1)), match.group(2)))
    return found


def make_date(first: int, second: int, third: int) -> date | None:
    """Build a date from Y-M-D or D-M-Y parts, with two digit years in this century."""
    if first > 31:
        year, month, day = first, second, third
    else:
        day, month, year = first, second, third
    if year < 100:
        year += 2000
    try:
        return date(year, month, day)
    except ValueError:
        return None


def event_date(lines: list[str], ref: EventRef) -> date:
    """Pick the event date from the page title, then the index, then the 1st of the month."""
    candidates: list[date | None] = []
    for line in lines:
        if line.startswith("# "):
            match = H1_DATE_RE.search(line)
            if match:
                candidates.append(make_date(*(int(part) for part in match.groups())))
            break
    candidates.append(ref.index_date)
    for candidate in candidates:
        if candidate and (candidate.year, candidate.month) == (ref.year, ref.month):
            return candidate
    return date(ref.year, ref.month, 1)


def split_cells(line: str) -> list[str]:
    cells = [cell.strip() for cell in line.strip().split("|")]
    if cells and cells[0] == "":
        cells = cells[1:]
    if cells and cells[-1] == "":
        cells = cells[:-1]
    return cells


def tables_of(lines: list[str]) -> Iterator[tuple[list[str], list[dict[str, str]]]]:
    """Yield (lower case column names, rows of raw cells) for every table."""
    for index in range(len(lines) - 1):
        columns = [cell.lower() for cell in split_cells(lines[index])]
        separator = lines[index + 1].replace(" ", "")
        if not re.fullmatch(r"\|?-{2,}(\|-{2,})+\|?", separator):
            continue
        rows: list[dict[str, str]] = []
        for line in lines[index + 2 :]:
            if "|" not in line or not line.strip():
                break
            rows.append(dict(zip(columns, split_cells(line))))
        yield columns, rows


def programme_rows(lines: list[str]) -> list[dict[str, str]]:
    """Read the programme overview table, the one with a Country or Language column."""
    for columns, rows in tables_of(lines):
        if "country" in columns or "language" in columns:
            return [{column: strip_markdown(cell) for column, cell in row.items()} for row in rows]
    return []


def plain_cell(text: str) -> str:
    return EMAIL_RE.sub("", strip_markdown(text)).strip()


def organizers_of(lines: list[str]) -> list[Organizer]:
    """Read every table with Name and Role columns. Most pages give it no heading."""
    found: dict[tuple[str, str], Organizer] = {}
    for columns, rows in tables_of(lines):
        if "name" not in columns or "role" not in columns:
            continue
        for row in rows:
            name, role = plain_cell(row.get("name", "")), plain_cell(row.get("role", ""))
            if not name or (name, role) in found:
                continue
            contact = plain_cell(row.get("contact", ""))
            handle = HANDLE_RE.search(contact)
            links = extract_links(row.get("contact", ""))
            found[name, role] = Organizer(
                name=name,
                role=role,
                contact=handle.group(0) if handle else contact,
                contact_url=links[0].url if links else "",
            )
    return list(found.values())


def session_blocks(lines: list[str]) -> list[tuple[str, int, list[str]]]:
    """Return (heading text, heading level, body lines) for every session on the page."""
    headings = headings_of(lines)
    start, end = 0, len(lines)
    candidates = headings
    for position, (index, level, text) in enumerate(headings):
        if strip_markdown(text).lower().startswith("presentations"):
            start = index + 1
            for later_index, later_level, _ in headings[position + 1 :]:
                if later_level <= level:
                    end = later_index
                    break
            candidates = [h for h in headings if start <= h[0] < end]
            break
    if not candidates:
        return []
    if start == 0:
        session_level = 2 if any(level == 2 for _, level, _ in candidates) else min(level for _, level, _ in candidates)
    else:
        session_level = min(level for _, level, _ in candidates)

    blocks: list[tuple[str, int, list[str]]] = []
    for position, (index, level, text) in enumerate(candidates):
        if level != session_level or is_boilerplate(text):
            continue
        block_end = end
        for later_index, later_level, _ in headings:
            if later_index > index and later_level <= session_level:
                block_end = min(block_end, later_index)
                break
        blocks.append((text, level, lines[index + 1 : block_end]))
    return blocks


def extract_links(text: str) -> list[Link]:
    """Collect markdown and bare http(s) links in order, without duplicates."""
    links: list[Link] = []
    seen: set[str] = set()
    for match in MD_LINK_RE.finditer(text):
        add_link(links, seen, strip_markdown(match.group(1)), match.group(2))
    for match in BARE_URL_RE.finditer(MD_LINK_RE.sub("", text)):
        add_link(links, seen, "", match.group(0))
    return links


def add_link(links: list[Link], seen: set[str], label: str, url: str) -> None:
    url = url.strip().rstrip(".")
    if not re.match(r"^https?://", url, re.I) or url in seen:
        return
    seen.add(url)
    links.append(Link(label=label, url=url))


def youtube_id_of(url: str) -> str:
    match = YOUTUBE_ID_RE.search(url)
    if match and VALID_YOUTUBE_ID_RE.match(match.group(1)):
        return match.group(1)
    return ""


def split_people(text: str) -> list[str]:
    people = []
    for part in re.split(r"[,;\n]", text):
        part = re.sub(r"[<(\[]\s*[>)\]]", "", EMAIL_RE.sub("", part))
        people.append(strip_markdown(part).strip(" ."))
    return [person for person in people if person]


def demote_heading(line: str, session_level: int) -> str:
    """Re-level a sub-heading of a session so the topic page has no skipped levels."""
    match = HEADING_RE.match(line)
    if not match:
        return line
    level = max(2, 2 + len(match.group(1)) - session_level - 1)
    return f"{'#' * level} {match.group(2).rstrip(':').strip()}"


def clean_body(lines: Iterable[str]) -> str:
    """Tidy the session description and remove what must not be published."""
    text = "\n".join(line.rstrip() for line in lines)
    text = HTML_COMMENT_RE.sub("", text)
    text = re.sub(r"</?ins>", "", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = EMAIL_RE.sub("", text)
    # Hugo would run a shortcode written on the wiki, so the braces become entities.
    text = text.replace("{{", "&#123;&#123;")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def parse_session(number: int, heading: str, level: int, lines: list[str]) -> Session:
    session = Session(number=number, title=clean_title(heading))
    fields: dict[str, list[str]] = {}
    body: list[str] = []
    current: str | None = None
    in_fence = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        label = None if in_fence else LABEL_RE.match(stripped)
        name = FIELD_ALIASES.get(label.group(1).strip().rstrip(":").strip().lower()) if label else None
        if name:
            current = name
            fields.setdefault(name, [])
            if label.group(2).strip():
                fields[name].append(label.group(2))
            continue
        if not in_fence and HEADING_RE.match(line):
            current = None
            body.append(demote_heading(line, level))
            continue
        if current in LONG_FIELDS:
            fields[current].append(line)
            continue
        if current is not None:
            if stripped:
                fields[current].append(line)
                continue
            if fields[current]:
                current = None
            continue
        body.append(line)

    time_text = "\n".join(fields.get("time", []))
    time_links = extract_links(time_text)
    if time_links:
        session.time_label = time_links[0].label or strip_markdown(time_text)
        session.time_url = time_links[0].url
    else:
        session.time_label = strip_markdown(time_text)
    if "utc" in time_text.lower():
        match = TIME_RE.search(session.time_label) or TIME_RE.search(MD_LINK_RE.sub(r"\1", time_text))
        if match and int(match.group(1)) < 24 and int(match.group(2)) < 60:
            session.hour, session.minute = int(match.group(1)), int(match.group(2))

    session.duration = strip_markdown(" ".join(fields.get("duration", []))).rstrip(".")
    session.presenters = split_people("\n".join(fields.get("presenters", [])))
    session.hosts = split_people("\n".join(fields.get("hosts", [])))

    for link in extract_links("\n".join(fields.get("venue", []))):
        video = youtube_id_of(link.url)
        if video and not session.youtube_id:
            session.youtube_id, session.youtube_url = video, link.url
        elif "meet.jit.si/" in link.url and not session.jitsi_url:
            session.jitsi_url = link.url
        else:
            session.links.append(Link(label=link.label or link.url, url=link.url))
    if not session.youtube_id:
        for link in extract_links("\n".join(fields.get("description", []) + body)):
            video = youtube_id_of(link.url)
            if video:
                session.youtube_id, session.youtube_url = video, link.url
                break

    session.body = clean_body(fields.get("description", []) + [""] + body)
    return session


def match_programme(sessions: list[Session], rows: list[dict[str, str]]) -> None:
    """Copy Country and Language from the programme table onto each session."""
    by_title = {normalise(row.get("title") or row.get("name") or ""): row for row in rows}
    for position, session in enumerate(sessions):
        key = normalise(session.title)
        row = by_title.get(key)
        if row is None:
            row = next(
                (r for title, r in by_title.items() if title and key and (title.startswith(key) or key.startswith(title))),
                None,
            )
        if row is None and len(rows) == len(sessions):
            row = rows[position]
        if row:
            session.country = row.get("country", "")
            session.language = row.get("language", "")


def parse_event(markdown: str, ref: EventRef) -> Event:
    lines = markdown.replace("\r\n", "\n").split("\n")
    sessions = [
        parse_session(number, heading, level, block)
        for number, (heading, level, block) in enumerate(session_blocks(lines), start=1)
    ]
    match_programme(sessions, programme_rows(lines))
    # Filter after the match, which can pair sessions and table rows by position.
    sessions = [session for session in sessions if not is_placeholder(session.title)]
    return Event(ref=ref, date=event_date(lines, ref), sessions=sessions, organizers=organizers_of(lines))


def slugify(title: str) -> str:
    ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_title.lower()).strip("-")
    if len(slug) > MAX_SLUG_LENGTH:
        slug = slug[:MAX_SLUG_LENGTH].rsplit("-", 1)[0]
    return slug or "session"


def unique_slugs(titles: list[str]) -> list[str]:
    slugs: list[str] = []
    used: set[str] = set()
    for title in titles:
        base = slugify(title)
        slug, counter = base, 2
        while slug in used:
            slug, counter = f"{base}-{counter}", counter + 1
        used.add(slug)
        slugs.append(slug)
    return slugs


def yaml_value(value: object) -> str:
    """JSON scalars are valid YAML, so quotes and colons in wiki text stay safe."""
    return json.dumps(value, ensure_ascii=False)


def front_matter(items: list[tuple[str, object]]) -> str:
    out = ["---"]
    for key, value in items:
        if value in ("", None, []):
            continue
        if isinstance(value, list):
            out.append(f"{key}:")
            for entry in value:
                if isinstance(entry, (Link, Organizer)):
                    filled = [(name, text) for name, text in asdict(entry).items() if text]
                    for position, (name, text) in enumerate(filled):
                        out.append(f"{'    ' if position else '  - '}{name}: {yaml_value(text)}")
                else:
                    out.append(f"  - {yaml_value(entry)}")
        else:
            out.append(f"{key}: {yaml_value(value)}")
    out.append("---")
    return "\n".join(out) + "\n"


def session_date(event: Event, session: Session) -> str:
    if session.hour is None or session.minute is None:
        return event.date.isoformat()
    moment = datetime(event.date.year, event.date.month, event.date.day, session.hour, session.minute)
    return moment.strftime("%Y-%m-%dT%H:%M:00Z")


def render_topic(event: Event, session: Session) -> str:
    header = front_matter(
        [
            ("title", session.title),
            ("date", session_date(event, session)),
            ("session", session.number),
            ("event", event.ref.page),
            ("wiki_url", event.ref.wiki_url),
            ("time", session.time_label),
            ("time_url", session.time_url),
            ("duration", session.duration),
            ("presenters", session.presenters),
            ("hosts", session.hosts),
            ("organizers", event.organizers),
            ("country", session.country),
            ("language", session.language),
            ("youtube_id", session.youtube_id),
            ("youtube_url", session.youtube_url),
            ("jitsi_url", session.jitsi_url),
            ("links", session.links),
        ]
    )
    return header + ("\n" + session.body + "\n" if session.body else "")


def render_month(event: Event) -> str:
    return front_matter(
        [
            ("title", event.ref.month_title),
            ("date", event.date.isoformat()),
            ("event", event.ref.page),
            ("wiki_url", event.ref.wiki_url),
        ]
    )


def render_year(year: int) -> str:
    return front_matter([("title", str(year)), ("date", f"{year}-01-01")])


def render_root() -> str:
    return front_matter([("title", "All open days")])


def month_dir(root: Path, ref: EventRef) -> Path:
    return root / f"{ref.year:04d}" / f"{ref.month:02d}"


def write_event(root: Path, event: Event) -> None:
    folder = month_dir(root, event.ref)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "_index.md").write_text(render_month(event), encoding="utf-8")
    slugs = unique_slugs([session.title for session in event.sessions])
    for slug, session in zip(slugs, event.sessions):
        (folder / f"{slug}.md").write_text(render_topic(event, session), encoding="utf-8")


def write_site(results: list[tuple[EventRef, Event | None]], out_dir: Path) -> None:
    """Rebuild out_dir from the results. A None result keeps that month's old folder."""
    out_dir.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".events-", dir=out_dir.parent))
    try:
        (staging / "_index.md").write_text(render_root(), encoding="utf-8")
        written: set[tuple[int, int]] = set()
        for ref, event in results:
            key = (ref.year, ref.month)
            if key in written:
                print(f"Skipping {ref.page}: another page already covers {ref.month_title}", file=sys.stderr)
                continue
            year_dir = staging / f"{ref.year:04d}"
            year_dir.mkdir(exist_ok=True)
            (year_dir / "_index.md").write_text(render_year(ref.year), encoding="utf-8")
            if event is not None:
                write_event(staging, event)
                written.add(key)
                continue
            previous = month_dir(out_dir, ref)
            if previous.is_dir():
                print(f"Keeping the previous files for {ref.page}", file=sys.stderr)
                shutil.copytree(previous, month_dir(staging, ref))
                written.add(key)
            else:
                print(f"No page found for {ref.page}", file=sys.stderr)
        for year_dir in list(staging.iterdir()):
            if year_dir.is_dir() and not any(child.is_dir() for child in year_dir.iterdir()):
                shutil.rmtree(year_dir)

        retired = out_dir.with_name(f".{out_dir.name}-old")
        if retired.exists():
            shutil.rmtree(retired)
        if out_dir.exists():
            out_dir.rename(retired)
        staging.rename(out_dir)
        if retired.exists():
            shutil.rmtree(retired)
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def main() -> int:
    http = make_session()
    index = fetch_text(http, INDEX_PAGE)
    if index is None:
        print(f"The wiki page {INDEX_PAGE} was not found, so nothing was changed.", file=sys.stderr)
        return 1
    refs = parse_index(index)
    if not refs:
        print(f"No event pages were found on {INDEX_PAGE}, so nothing was changed.", file=sys.stderr)
        return 1

    results: list[tuple[EventRef, Event | None]] = []
    for ref in refs:
        markdown = fetch_text(http, ref.page)
        results.append((ref, parse_event(markdown, ref) if markdown is not None else None))

    write_site(results, CONTENT_DIR)
    topics = sum(len(event.sessions) for _, event in results if event)
    print(f"Wrote {topics} topics from {len(refs)} open day pages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
