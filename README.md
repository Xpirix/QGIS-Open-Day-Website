# 🌐 QGIS Open Day Website [![DPG Badge](https://img.shields.io/badge/Verified-DPG-3333AB?logo=data:image/svg%2bxml;base64,PHN2ZyB3aWR0aD0iMzEiIGhlaWdodD0iMzMiIHZpZXdCb3g9IjAgMCAzMSAzMyIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTE0LjIwMDggMjEuMzY3OEwxMC4xNzM2IDE4LjAxMjRMMTEuNTIxOSAxNi40MDAzTDEzLjk5MjggMTguNDU5TDE5LjYyNjkgMTIuMjExMUwyMS4xOTA5IDEzLjYxNkwxNC4yMDA4IDIxLjM2NzhaTTI0LjYyNDEgOS4zNTEyN0wyNC44MDcxIDMuMDcyOTdMMTguODgxIDUuMTg2NjJMMTUuMzMxNCAtMi4zMzA4MmUtMDVMMTEuNzgyMSA1LjE4NjYyTDUuODU2MDEgMy4wNzI5N0w2LjAzOTA2IDkuMzUxMjdMMCAxMS4xMTc3TDMuODQ1MjEgMTYuMDg5NUwwIDIxLjA2MTJMNi4wMzkwNiAyMi44Mjc3TDUuODU2MDEgMjkuMTA2TDExLjc4MjEgMjYuOTkyM0wxNS4zMzE0IDMyLjE3OUwxOC44ODEgMjYuOTkyM0wyNC44MDcxIDI5LjEwNkwyNC42MjQxIDIyLjgyNzdMMzAuNjYzMSAyMS4wNjEyTDI2LjgxNzYgMTYuMDg5NUwzMC42NjMxIDExLjExNzdMMjQuNjI0MSA5LjM1MTI3WiIgZmlsbD0id2hpdGUiLz4KPC9zdmc+Cg==)](https://blog.qgis.org/2025/02/08/qgis-recognized-as-digital-public-good/)


> ## 👋 Welcome to the QGIS Open Day Website!
>
> **This repository holds the source code of the QGIS Open Day website.** On the last Friday of every month, the QGIS community meets online for the QGIS Open Day (QOD). This site lists every session, with its recording.
>
> Here you will find what you need to **build, develop and contribute** to the site.
>
> ### ⚠️ Note on Subdomain Websites
>
> **This repository is _only_ for the QGIS Open Day website.**
>
> The other QGIS websites each have their own repository and contribution process:
>
> - [blog.qgis.org](https://blog.qgis.org) ([GitHub: QGIS-Blog-Website](https://github.com/qgis/QGIS-Blog-Website)): QGIS Blog
> - [plugins.qgis.org](https://plugins.qgis.org) ([GitHub: QGIS-Plugins-Website](https://github.com/qgis/QGIS-Plugins-Website)): QGIS Plugins Repository
> - [hub.qgis.org](https://hub.qgis.org) ([GitHub: QGIS-Hub-Website](https://github.com/qgis/QGIS-Hub-Website)): QGIS Resources Hub
> - [feed.qgis.org](https://feed.qgis.org) ([GitHub: qgis-feed](https://github.com/qgis/qgis-feed)): QGIS Feed Manager
> - [qgis.org](https://qgis.org) ([GitHub: QGIS-Website](https://github.com/qgis/QGIS-Website)): QGIS Main Website
> - [members.qgis.org](https://members.qgis.org) ([GitHub: QGIS-Members-Website](https://github.com/qgis/QGIS-Members-Website)): QGIS Sustaining Members Portal
> - [certification.qgis.org](https://certification.qgis.org) ([GitHub: QGIS-Certification-Website](https://github.com/qgis/QGIS-Certification-Website)): QGIS Certification Programme Platform
> - [changelog.qgis.org](https://changelog.qgis.org) ([GitHub: QGIS-Changelog-Website](https://github.com/qgis/QGIS-Changelog-Website)): QGIS Changelog Manager

![-----------------------------------------------------](./img/green-gradient.png)


<!-- TABLE OF CONTENTS -->
<h2 id="table-of-contents"> 📖 Table of Contents</h2>

<details open="open">
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#-project-overview"> 🚀 Project Overview </a></li>
    <li><a href="#-how-the-topics-are-made"> 📅 How the topics are made </a></li>
    <li><a href="#-qa-status"> 🚥 QA Status </a></li>
    <li><a href="#-license"> 📜 License </a></li>
    <li><a href="#-folder-structure"> 📂 Folder Structure </a></li>
    <li><a href="#-using-ai-large-language-models"> 🤖 Using 'AI' (Large Language Models) </a></li>
    <li><a href="#️-scripts-overview"> 🛠️ Scripts Overview </a></li>
    <li><a href="#-using-the-nix-flake"> 🧊 Using the Nix Flake </a></li>
    <li><a href="#-contributing"> ✨ Contributing </a></li>
    <li><a href="#-have-questions"> 🙋 Have Questions? </a></li>
    <li><a href="#-contributors"> 🧑‍💻👩‍💻 Contributors </a></li>
  </ol>
</details>

![-----------------------------------------------------](./img/green-gradient.png)


## 🚀 Project Overview

The QGIS Open Day website lists every session of the monthly QGIS Open Day, from the first QGIS Hack Friday in August 2020 to the next open day. You can browse the sessions by year and month, read what each one is about, and watch the recording on the session page.

The site is built with [Hugo](https://gohugo.io/) and uses the [QGIS Hugo Website Theme](https://github.com/qgis/QGIS-Hugo-Website-Theme) on its `default-theme` branch. We do not write the sessions here. We copy them every night from the agenda pages on the [QGIS wiki](https://github.com/qgis/QGIS/wiki/QOD-Events).

![-----------------------------------------------------](./img/green-gradient.png)


## 📅 How the topics are made

The [QOD-Events](https://github.com/qgis/QGIS/wiki/QOD-Events) wiki page lists one agenda page for each open day, such as [QOD-October-2026](https://github.com/qgis/QGIS/wiki/QOD-October-2026). Each session on an agenda page becomes one topic on this site.

1. Every night at 01:00 UTC, the `update-open-days.yml` workflow runs `scripts/get_open_days.py`.
2. The script reads QOD-Events, then every agenda page it lists.
3. It rebuilds `content/events/` from scratch, with one folder per year and one per month.
4. The workflow commits any change, and the site deploys as usual.

The wiki is the source of truth. To fix a session, edit its agenda page on the wiki. Changes made by hand in `content/events/` are lost on the next run. If an agenda page disappears from the wiki, its month keeps the files from the last good run. If the wiki cannot be reached at all, the run stops and nothing changes.

Before the files are written, the script removes email addresses, HTML comments and Hugo shortcodes from the session text. Raw HTML in markdown is also switched off in `config.toml`, so nothing typed on the wiki runs on this site.

The content folder looks like this:

```plaintext
content/events/
  ├── _index.md                  # All open days
  └── 2026/
      ├── _index.md              # Open days in 2026
      └── 10/
          ├── _index.md          # October 2026, with the link to its agenda page
          └── using-qgis-to-make-maps-of-archaeological-sites.md
```

Each topic file carries these fields in its front matter:

| Field | Example | What it holds |
| --- | --- | --- |
| `title` | `Using QGIS to make maps of archaeological sites` | The session title, without the `Topic:` prefix |
| `date` | `2026-10-30T12:00:00Z` | The open day date, plus the start time in UTC when the wiki gives one |
| `session` | `3` | The order of the session on the agenda page |
| `event` | `QOD-October-2026` | The agenda page name |
| `wiki_url` | `https://github.com/qgis/QGIS/wiki/QOD-October-2026` | The agenda page |
| `time` | `12H00 UTC` | The time as written on the wiki |
| `time_url` | `https://www.timeanddate.com/...` | The link that shows the time in the reader's time zone |
| `duration` | `+/- 60 min` | The duration as written on the wiki |
| `presenters` | `["Matthew Beamish"]` | The presenters |
| `hosts` | `["Open Day team"]` | The hosts, on older pages |
| `organizers` | `[{name: "Selma", role: "Support", contact: "@selmavh", contact_url: "..."}]` | The open day team, from the table with Name and Role columns |
| `country` | `UK` | From the programme table |
| `language` | `EN` | From the programme table |
| `youtube_id` | `iT-YpPOf028` | The recording, embedded on the topic page |
| `youtube_url` | `https://youtube.com/live/iT-YpPOf028` | The recording link |
| `jitsi_url` | `https://meet.jit.si/...` | The Jitsi room |
| `links` | `[{label: "Slides", url: "..."}]` | Any other links from the venue line |

Fields the wiki leaves empty are left out. The session description becomes the body of the file. A session slot with no title, or with the template title "Title", is left out until someone fills it in on the wiki.

The wiki does not give GitHub accounts, so `data/organizers.json` maps each organizer name, as written on the wiki, to a GitHub login. The card then shows the GitHub picture and links the name to the profile. Without a login the card shows initials. Set `"telegram": false` when a handle on the wiki does not open the right Telegram profile. The card then links to the Telegram channel instead.

To run the scraper and its tests yourself:

```sh
nix develop
python3 -m unittest discover -s scripts/tests -v
./scripts/get_open_days.py
```

![-----------------------------------------------------](./img/green-gradient.png)

## 🚥 QA Status

### 🪪 Badges
| Badge | Description |
|-------|-------------|
| [![E2E Tests](https://github.com/qgis/QGIS-Open-Day-Website/actions/workflows/playwright-e2e.yml/badge.svg)](https://github.com/qgis/QGIS-Open-Day-Website/actions/workflows/playwright-e2e.yml) | End-to-end tests status (Playwright) |
| [![Deploy Hugo site to Pages](https://github.com/qgis/QGIS-Open-Day-Website/actions/workflows/github-pages.yml/badge.svg)](https://github.com/qgis/QGIS-Open-Day-Website/actions/workflows/github-pages.yml) | Deployment status to GitHub Pages |
| [![Scrape QGIS Open Day topics](https://github.com/qgis/QGIS-Open-Day-Website/actions/workflows/update-open-days.yml/badge.svg)](https://github.com/qgis/QGIS-Open-Day-Website/actions/workflows/update-open-days.yml) | Nightly scrape of the QGIS wiki |
| ![License](https://img.shields.io/github/license/qgis/QGIS-Open-Day-Website.svg) | Repository license |
| ![](https://img.shields.io/github/issues/qgis/QGIS-Open-Day-Website.svg) | Open issues count |
| ![](https://img.shields.io/github/issues-closed/qgis/QGIS-Open-Day-Website.svg) | Closed issues count |
| ![](https://img.shields.io/github/issues-pr/qgis/QGIS-Open-Day-Website.svg) | Open pull requests count |
| ![](https://img.shields.io/github/issues-pr-closed/qgis/QGIS-Open-Day-Website.svg) | Closed pull requests count |

![-----------------------------------------------------](./img/green-gradient.png)


## 📜 License

This project is licensed under the MIT License. See the [LICENSE](./LICENSE) file for details.

![-----------------------------------------------------](./img/green-gradient.png)

## 📂 Folder Structure

```plaintext
QGIS-Open-Day-Website/
  ├── 🎨  assets/           # Site styles (sass/custom.sass and its partials)
  ├── ⚙️  config/           # Hugo configuration files for dev and production
  ├── 📄  content/          # Markdown content: the home page, events/ and funders/
  ├── 🖼️  img/              # Images used by this README
  ├── 🧩  layouts/          # Hugo templates and partials
  ├── 🧊  nix/              # Nix package and flake checks
  ├── 🧪  playwright/       # Playwright end-to-end tests
  ├── 🛠️  scripts/          # Scrapers and maintenance scripts, with their tests
  ├── 📄  static/           # Static files served as they are
  ├── 🎨  themes/           # The QGIS Hugo theme, as a git submodule
  ├── ⚙️  config.toml       # Main Hugo configuration file
  ├── 🤝  CONTRIBUTING.md   # Contribution guidelines
  ├── 📜  LICENSE           # Project license
  ├── ⚙️  Makefile          # Build and deployment commands
  ├── 📖  README.md         # This file
  ├── 📋  REQUIREMENTS.txt  # Python dependencies for the GitHub Actions (pip)
  ├── 🐚  flake.nix         # Nix flake environment definition
  └── 💡  vscode.sh*        # VSCode helper script for the Nix environment
```

![-----------------------------------------------------](./img/green-gradient.png)

## 🤖 Using 'AI' (Large Language Models)

We are fine with using LLM's and Generative Machine Learning to act as general assistants, but the following three guidelines should be followed:

1. **Repeatability:** Although we understand that repeatability is not possible generally, whenever you are verbatim using LLM or Generative Machine Learning outputs in this project, you **must** also provide the prompt that you used to generate the resource.
2. **Declaration:** Sharing the prompt above is implicit declaration that a machine learning assistant was used. If it is not obvious that a piece of work was generated, include the robot (🤖) icon next to a code snippet or text snippet.
3. **Validation:** Outputs generated by a virtual assistant should always be validated by a human and you, as contributor, take ultimate responsibility for the correct functionality of any code and the correct expression in any text or media you submit to this project.

![-----------------------------------------------------](./img/green-gradient.png)

## 🛠️ Scripts Overview

The `scripts/` folder holds the scrapers and maintenance scripts. Run each one from the project root.

| Script Name | Description |
|-------------|-------------|
| `scripts/get_open_days.py` | Copies the QGIS Open Day sessions from the QGIS wiki into `content/events/`. It runs every night. |
| `scripts/e2e-tests.sh` | Runs the Playwright tests against the local site. In `nix develop`, it is the `e2e-tests` command. |
| `scripts/get_members.py` | Fetches the sustaining members and their logos into `content/funders/`. |
| `scripts/get_commit_hash.sh` | Writes the current commit hash to `config/commit.toml`, for the site version in the footer. |
| `scripts/resize_image.py` | Resizes images, converts them to WebP and checks they are valid. |
| `scripts/tests/` | Unit tests for `get_open_days.py`, run with `python3 -m unittest discover -s scripts/tests -v`. |
| `vscode.sh` | Starts VSCode with the settings and extensions this project uses. |

![-----------------------------------------------------](./img/green-gradient.png)


## 🧊 Using the Nix Flake

The development environment uses Nix flakes. See <https://nixos.wiki/wiki/Flakes> for more details.

Start the Nix development environment and the Hugo server:

```sh
nix develop # Add --experimental-features 'nix-command flakes' if you have not enabled Nix flakes
hugo server
```

Build the website, then run the checks, which include the scraper tests and a smoke test of the built site:

```sh
nix build .#packages.x86_64-linux
nix flake check
```

![-----------------------------------------------------](./img/green-gradient.png)


## ✨ Contributing

We welcome contributions! Please read [CONTRIBUTING.md](CONTRIBUTING.md) to get started. To add or fix a session, edit the agenda page on the QGIS wiki, as [CONTRIBUTING.md](CONTRIBUTING.md#-adding-or-fixing-a-session) explains.

![-----------------------------------------------------](./img/green-gradient.png)

## 🙋 Have Questions?

Have questions or feedback? Open an issue or send a pull request. For questions about the open days themselves, join the [QGIS Open Day Telegram channel](https://t.me/joinchat/Aq2V5RPoxYYhXqUPoxRWPQ).

![-----------------------------------------------------](./img/green-gradient.png)
## 🧑‍💻👩‍💻 Contributors

- [Tim Sutton](https://github.com/timlinux): Original author and lead maintainer of the QGIS Blog Website, which this site grew from
- [Kontur Team](https://www.kontur.io): Responsible for the design and development of the current website theme
- [Lova Andriarimalala](https://github.com/Xpirix): Core developer and ongoing maintainer
- [QGIS Contributors](https://github.com/qgis/QGIS-Open-Day-Website/graphs/contributors): See the full list of contributors who have helped make this website possible.

![-----------------------------------------------------](./img/green-gradient.png)

Made with ❤️ by Tim Sutton (@timlinux), Lova Andriarimalala (@Xpirix) and QGIS Contributors.
