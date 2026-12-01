"""Tests for scripts/get_open_days.py.

Run them from the repository root::

    python3 -m unittest discover -s scripts/tests -v

The fixtures are copies of real QGIS wiki pages, with email addresses replaced.
"""

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import get_open_days as qod  # noqa: E402  (the scripts folder must be on sys.path first)

FIXTURES = HERE / "fixtures"

SYNTHETIC = """# QGIS Open Day (30-05-26)

# Presentations

## Topic: Maps: "quoted" & {{< script >}}

**Time:** 29 May 2026 [14h30 UTC](https://www.timeanddate.com/worldclock/fixedtime.html?iso=20260529T1430)

**Venue:** [YouTube](https://www.youtube.com/watch?v=abcdefghijk), [Slides](https://example.org/slides), [Bad](javascript:alert(1)), [Not video](https://youtube.com/live/short)

**Presenters:** Ana (ana@example.org), Bo

**Description:**
Write to ana@example.org or bo (at) example.org.
<!-- hidden note -->
Run {{< script src="x" >}} now.

### Agenda:

* Item

# Code of Conduct

Be kind.
"""


def fixture(name: str) -> str:
    return (FIXTURES / f"{name}.md").read_text(encoding="utf-8")


INDEX = qod.parse_index(fixture("QOD-Events"))
REFS = {ref.page: ref for ref in INDEX}


def event(page: str) -> qod.Event:
    return qod.parse_event(fixture(page), REFS[page])


def synthetic() -> qod.Event:
    ref = qod.EventRef(page="QOD-May-2026", year=2026, month=5, index_date=date(2026, 5, 29))
    return qod.parse_event(SYNTHETIC, ref)


def snapshot(root: Path) -> dict[str, bytes]:
    return {str(path.relative_to(root)): path.read_bytes() for path in root.rglob("*") if path.is_file()}


class ParseIndexTest(unittest.TestCase):
    def test_reads_every_event_page_in_order(self) -> None:
        self.assertEqual(len(INDEX), 64)
        self.assertEqual(INDEX[0].page, "QOD-November-2026")
        self.assertEqual((INDEX[0].year, INDEX[0].month), (2026, 11))
        self.assertEqual(INDEX[-1].page, "QHF-August-2020")
        self.assertEqual(INDEX[-1].index_date, date(2020, 8, 28))

    def test_rejects_unsafe_or_unknown_page_names(self) -> None:
        markdown = "\n".join(
            [
                "[May](QOD-May-2026)|29.05.2026",
                "[May again](QOD-May-2026)|29.05.2026",
                "[Escape](../evil)|01.01.2026",
                "[Typo](QOD-Smarch-2026)|01.01.2026",
                "[Full URL](https://example.org/QOD-May-2026)|01.01.2026",
            ]
        )
        self.assertEqual([ref.page for ref in qod.parse_index(markdown)], ["QOD-May-2026"])


class SessionSplittingTest(unittest.TestCase):
    def test_session_counts_for_each_page_format(self) -> None:
        expected = {
            "QOD-October-2026": 5,
            "QOD-November-2026": 5,
            "QOD-July-2021": 3,
            "QHF-March-2021": 4,
            "QHF-September-2020": 1,
            "QHF-August-2020": 1,
        }
        for page, count in expected.items():
            with self.subTest(page=page):
                self.assertEqual(len(event(page).sessions), count)

    def test_titles_lose_the_topic_prefix(self) -> None:
        self.assertEqual(event("QOD-October-2026").sessions[0].title, "What happened in QGIS this month?")
        self.assertEqual(event("QOD-November-2026").sessions[2].title, "Automating QGIS with Agentic AI")

    def test_boilerplate_headings_are_not_sessions(self) -> None:
        self.assertEqual(event("QHF-September-2020").sessions[0].title, "QGIS AMA (Ask Me Anything)!!!")

    def test_unfilled_template_slots_are_left_out(self) -> None:
        markdown = "\n".join(
            [
                "# Programme overview",
                "",
                "|No.|Country|Language|Title|",
                "|---|---|---|---|",
                "|1|||TBD|",
                "|2|||TBD|",
                "|3|PT|EN|Closing remarks|",
                "|4|||TBD|",
                "",
                "# Presentations",
                "",
                "## Topic: ",
                "",
                "**Duration:** +/- 60 min",
                "",
                "## Topic: Title",
                "",
                "**Presenters:** Name",
                "",
                "## Topic: Title search in QGIS",
                "",
                "**Presenters:** Ana",
                "",
                "## ",
                "",
                "**Duration:** +/- 60 min",
            ]
        )
        ref = qod.EventRef(page="QOD-May-2026", year=2026, month=5, index_date=date(2026, 5, 29))
        sessions = qod.parse_event(markdown, ref).sessions
        self.assertEqual([s.title for s in sessions], ["Title search in QGIS"])
        self.assertEqual(sessions[0].number, 3)
        self.assertEqual((sessions[0].country, sessions[0].language), ("PT", "EN"))

    def test_sessions_are_numbered_in_page_order(self) -> None:
        self.assertEqual([s.number for s in event("QOD-July-2021").sessions], [1, 2, 3])


class SessionFieldsTest(unittest.TestCase):
    def test_recent_format_fields(self) -> None:
        session = event("QOD-October-2026").sessions[0]
        self.assertEqual(session.presenters, ["Selma Vidimlic Husic/Hefni Azzahra", "Tim Sutton", "Marco Serusi"])
        self.assertEqual(session.youtube_id, "YxmTT_wCz2g")
        self.assertEqual(session.jitsi_url, "https://meet.jit.si/QODUpdatesfromQGISandLaax")
        self.assertEqual(session.time_label, "10H00 UTC")
        self.assertEqual((session.hour, session.minute), (10, 0))
        self.assertTrue(session.time_url.startswith("https://www.timeanddate.com/"))
        self.assertEqual(session.duration, "+/- 60 min")
        self.assertEqual(session.country, "BA/ID, ES, PT")
        self.assertEqual(session.language, "EN")
        self.assertIn("QGIS User Conference 2026", session.body)

    def test_youtube_link_shapes(self) -> None:
        self.assertEqual(event("QOD-October-2026").sessions[1].youtube_id, "UuQ8or2VC84")
        self.assertEqual(event("QOD-July-2021").sessions[0].youtube_id, "w6Z2bDfDIxw")
        self.assertEqual(event("QHF-September-2020").sessions[0].youtube_id, "S_Av0zeW_XA")

    def test_presenters_spread_over_several_lines(self) -> None:
        session = event("QOD-November-2026").sessions[0]
        self.assertEqual(session.presenters, ["Selma Vidimlic Husic/Hefni Azzahra", "Tim Sutton", "Marco Serusi"])

    def test_unlabelled_description_and_host(self) -> None:
        session = event("QHF-March-2021").sessions[0]
        self.assertEqual(session.presenters, ["Saber Razmjooei"])
        self.assertEqual(session.hosts, ["Open Day team"])
        self.assertEqual(session.youtube_id, "UT5xcvcNQR0")
        self.assertTrue(session.body.startswith('"[Input app](https://inputapp.io)'))
        self.assertEqual(session.language, "English")

    def test_programme_falls_back_to_row_order(self) -> None:
        session = event("QHF-March-2021").sessions[1]
        self.assertEqual(session.presenters, ["Gavin Fleming"])
        self.assertEqual(session.language, "English")

    def test_hackfriday_format(self) -> None:
        session = event("QHF-August-2020").sessions[0]
        self.assertEqual(session.presenters, ["Charles Dixon-Paver"])
        self.assertEqual(session.jitsi_url, "https://meet.jit.si/QHackFriday")
        self.assertEqual(session.youtube_id, "")
        self.assertEqual((session.hour, session.minute), (12, 0))
        self.assertIn("## Background", session.body)
        self.assertIn("## Agenda", session.body)
        self.assertNotIn("Your name here", session.body)
        self.assertNotIn("example.org", session.body)

    def test_links_are_sorted_into_video_slides_and_dropped(self) -> None:
        session = synthetic().sessions[0]
        self.assertEqual(session.youtube_id, "abcdefghijk")
        self.assertEqual([link.label for link in session.links], ["Slides", "Not video"])
        self.assertFalse(any("javascript" in link.url for link in session.links))

    def test_emails_comments_and_shortcodes_are_removed_from_the_body(self) -> None:
        session = synthetic().sessions[0]
        self.assertEqual(session.presenters, ["Ana", "Bo"])
        self.assertNotIn("example.org", session.body)
        self.assertNotIn("hidden note", session.body)
        self.assertNotIn("{{", session.body)
        self.assertIn("&#123;&#123;< script", session.body)
        self.assertIn("## Agenda", session.body)
        self.assertNotIn("Be kind", session.body)


class OrganizersTest(unittest.TestCase):
    def test_table_without_a_heading(self) -> None:
        for page in ("QOD-October-2026", "QOD-November-2026"):
            with self.subTest(page=page):
                organizers = event(page).organizers
                self.assertEqual([o.name for o in organizers], ["Selma", "Hefni", "Seabilwe", "Victoria"])
                self.assertEqual(organizers[0].role, "Session planning and speaker coordination")
                self.assertEqual(organizers[0].contact, "@selmavh")
                self.assertTrue(organizers[0].contact_url.startswith("https://t.me/"))
                self.assertEqual(organizers[3].contact, "@Victoria Neema")

    def test_table_under_an_organisers_heading(self) -> None:
        self.assertEqual([o.name for o in event("QOD-July-2021").organizers], ["Amy", "Zinzi", "Seabilwe", "Victoria"])

    def test_pages_without_the_table(self) -> None:
        for page in ("QHF-August-2020", "QHF-September-2020"):
            with self.subTest(page=page):
                self.assertEqual(event(page).organizers, [])

    def test_tables_are_merged_and_contacts_are_cleaned(self) -> None:
        markdown = "\n".join(
            [
                "No | Name | Role | Contact",
                "---|------|------|-------",
                "1 | Ana | Support | [Write](javascript:alert(1)) ana@example.org",
                "2 | Bo | Support |",
                "3 |  | Support | nobody",
                "",
                "# Brazilian edition",
                "",
                "No | Name | Role | Contact",
                "---|------|------|-------",
                "1 | Bo | Support |",
                "2 | Cy | Promotion | [Mail](mailto:cy@example.org)",
            ]
        )
        organizers = qod.organizers_of(markdown.split("\n"))
        self.assertEqual([o.name for o in organizers], ["Ana", "Bo", "Cy"])
        self.assertTrue(all(o.contact_url == "" for o in organizers))
        self.assertFalse(any("example.org" in o.contact for o in organizers))

    def test_every_topic_carries_the_organizers(self) -> None:
        parsed = event("QOD-October-2026")
        for session in parsed.sessions:
            text = qod.render_topic(parsed, session)
            self.assertIn(
                'organizers:\n  - name: "Selma"\n    role: "Session planning and speaker coordination"\n'
                '    contact: "@selmavh"\n    contact_url: "https://t.me/',
                text,
            )


class EventDateTest(unittest.TestCase):
    def test_title_date_formats(self) -> None:
        self.assertEqual(event("QOD-October-2026").date, date(2026, 10, 30))
        self.assertEqual(event("QHF-March-2021").date, date(2021, 3, 26))
        self.assertEqual(synthetic().date, date(2026, 5, 30))

    def test_index_date_when_the_page_has_no_title_date(self) -> None:
        self.assertEqual(event("QHF-August-2020").date, date(2020, 8, 28))

    def test_dates_from_another_month_are_ignored(self) -> None:
        ref = qod.EventRef(page="QOD-February-2024", year=2024, month=2, index_date=date(2024, 1, 26))
        self.assertEqual(qod.parse_event("# QGIS Open Day (23-02-2024)\n", ref).date, date(2024, 2, 23))
        self.assertEqual(qod.parse_event("No title here\n", ref).date, date(2024, 2, 1))

    def test_topic_date_includes_the_utc_time(self) -> None:
        parsed = synthetic()
        self.assertEqual(qod.session_date(parsed, parsed.sessions[0]), "2026-05-30T14:30:00Z")
        hackfriday = event("QHF-September-2020")
        self.assertEqual(qod.session_date(hackfriday, hackfriday.sessions[0]), "2020-09-25T10:00:00Z")


class SlugTest(unittest.TestCase):
    def test_ascii_folding(self) -> None:
        self.assertEqual(qod.slugify("Café: QGIS – 3D!"), "cafe-qgis-3d")

    def test_empty_title(self) -> None:
        self.assertEqual(qod.slugify("!!!"), "session")

    def test_long_titles_are_cut_at_a_word(self) -> None:
        slug = qod.slugify("word " * 40)
        self.assertLessEqual(len(slug), qod.MAX_SLUG_LENGTH)
        self.assertFalse(slug.endswith("-"))

    def test_duplicates_within_a_month(self) -> None:
        self.assertEqual(qod.unique_slugs(["A b", "A-b", "a B"]), ["a-b", "a-b-2", "a-b-3"])


class RenderTest(unittest.TestCase):
    def test_topic_front_matter(self) -> None:
        parsed = event("QOD-July-2021")
        text = qod.render_topic(parsed, parsed.sessions[0])
        self.assertTrue(
            text.startswith(
                "---\n"
                'title: "Touring the QGIS model builder and surrounding ecosystem"\n'
                'date: "2021-07-30T11:00:00Z"\n'
                "session: 1\n"
                'event: "QOD-July-2021"\n'
                'wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-July-2021"\n'
            )
        )
        self.assertIn('presenters:\n  - "Charlie"\n', text)
        self.assertIn('youtube_id: "w6Z2bDfDIxw"\n', text)
        self.assertNotIn("hosts:", text)

    def test_quotes_and_colons_stay_inside_the_value(self) -> None:
        parsed = synthetic()
        text = qod.render_topic(parsed, parsed.sessions[0])
        self.assertIn('title: "Maps: \\"quoted\\" & {{< script >}}"\n', text)
        self.assertIn('links:\n  - label: "Slides"\n    url: "https://example.org/slides"\n', text)

    def test_month_front_matter(self) -> None:
        self.assertEqual(
            qod.render_month(event("QOD-October-2026")),
            "---\n"
            'title: "October 2026"\n'
            'date: "2026-10-30"\n'
            'event: "QOD-October-2026"\n'
            'wiki_url: "https://github.com/qgis/QGIS/wiki/QOD-October-2026"\n'
            "---\n",
        )


class WriteSiteTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "events"
        self.october = (REFS["QOD-October-2026"], event("QOD-October-2026"))
        self.july = (REFS["QOD-July-2021"], event("QOD-July-2021"))

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_writes_the_tree(self) -> None:
        qod.write_site([self.october, self.july], self.out)
        for path in (
            "_index.md",
            "2026/_index.md",
            "2026/10/_index.md",
            "2021/07/touring-the-qgis-model-builder-and-surrounding-ecosystem.md",
        ):
            with self.subTest(path=path):
                self.assertTrue((self.out / path).is_file())
        self.assertEqual(len(list((self.out / "2026" / "10").glob("*.md"))), 6)

    def test_a_second_run_changes_nothing(self) -> None:
        qod.write_site([self.october, self.july], self.out)
        first = snapshot(self.out)
        qod.write_site([self.october, self.july], self.out)
        self.assertEqual(snapshot(self.out), first)

    def test_a_failed_month_keeps_its_files(self) -> None:
        qod.write_site([self.october, self.july], self.out)
        first = snapshot(self.out)
        qod.write_site([self.october, (self.july[0], None)], self.out)
        self.assertEqual(snapshot(self.out), first)

    def test_months_gone_from_the_index_are_removed(self) -> None:
        qod.write_site([self.october, self.july], self.out)
        qod.write_site([self.october], self.out)
        self.assertFalse((self.out / "2021").exists())

    def test_a_month_that_never_loaded_is_left_out(self) -> None:
        qod.write_site([self.october, (self.july[0], None)], self.out)
        self.assertFalse((self.out / "2021").exists())

    def test_no_staging_folders_are_left_behind(self) -> None:
        qod.write_site([self.october], self.out)
        qod.write_site([self.october], self.out)
        self.assertEqual([path.name for path in Path(self.tmp.name).iterdir()], ["events"])


if __name__ == "__main__":
    unittest.main()
