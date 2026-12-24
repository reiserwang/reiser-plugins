# reiser-plugins

**English** · [繁體中文](README.zh-TW.md)

Claude plugin marketplace — Office document tooling, house-style templates, and Taiwan legal research.

> **Private repository.** These plugins encode house design style. Before any change to visibility, re-read every skill **and unzip every bundled `.pptx`** looking for organisation names, product names, roadmap language, partner names, device SKUs, classification markings, internal file paths and personal identifiers — none belong in a public repo. `docProps/core.xml` inside a `.pptx` records the last editor's name; check it. See [Leak check](#leak-check).

---

## What you get

Two plugins.

| Plugin | What it's for |
|---|---|
| `office-cli` | Decks, reports and workbooks in a house style — five skills, five interchangeable design templates, and a content gate that reads the argument rather than the formatting. |
| `tw-legal-rag` | Taiwan court judgments and 行政函釋 — semantic retrieval with citation discipline wired in. |

### office-cli

| Skill | What it does |
|---|---|
| `house-style` | **The entry point.** Picks the design template, then picks the tool — copy a template, generate a new deck, or edit an existing file. |
| `officecli-setup` | Verifies the `officecli` binary and drives the shared mechanics — schema lookup, JSON batch builds, resident mode, flushing. Run first in a fresh session. |
| `pptx-cli` | Slide decks — build, edit, audit, render to PNG. |
| `docx-cli` | Reports, memos, board papers, approval routing forms, tracked changes. |
| `xlsx-cli` | Financial models, KPI workbooks, pivots, charts, with live formulas. |

| Template | Field | Accent | Use it for |
|---|---|---|---|
| **ANA Blue** | white | deep blue `#0B318F` | anything brand-facing — board, regulator, investor, customer, partner |
| **Yukima 雪間** | cool blue-grey | slate `#4B6F87` | research, ESG and sustainability, long-form analysis |
| **Reiser Warm** | warm cream | coral `#CC785C` | personal work, drafts, internal thinking documents |
| **SKS Dark** | midnight navy | amber `#B57319` | screen-first work — on-stage and on-screen decks, product walkthroughs, launch sets, operations views |
| **SKS Blue** | white **and** midnight navy | blue `#2F55F0` | product and platform work that sits next to the live product site — ships a light and a dark file |

All five carry the same 19 named layouts on the same 1440 × 810 pt grid, so switching between them is a restyle, not a rebuild. Each is built on 60-30-10 by area, and every contrast ratio for every palette is generated into `references/contrast-matrix.md` rather than typed by hand.

*SKS Blue* is the only one with two fields: a white page and a near-black page sharing one accent, one grid and one chart ramp. Its three divider layouts are identical in both files, so switching a deck between them changes only the content pages. The ramp is pitched at a single luminance so a series never changes hue across that switch — which is also why no series colour is text-safe in either theme.

*SKS Dark* inverts the arrangement onto a dark field: the tints step up from midnight rather than down from white, and its accent runs three value steps of one warm — amber for area, gold for type, deep amber for the full-bleed divider fields — because on a dark ground no single warm can do all three jobs and stay legible.

*Yukima* (雪間) is the early-spring word for bare ground appearing through melting snow — the palette runs snow-blues through fresh greens to warm earth, and its swatches keep their Japanese seasonal names.

---

### tw-legal-rag

Semantic retrieval over ~22M Taiwan court judgments plus administrative interpretations (行政函釋, 稅務函釋, 憲法解釋), fronted by the public TLR endpoint. Retrieval only — it generates no legal advice and endorses no model's output.

| Skill | What it does |
|---|---|
| `judgment-research` | Search judgments and 函釋, read full text, answer with verifiable citations. |
| `citation-check` | Package judgments for another AI, and audit an answer's citations for fabricated case numbers. |

Two constraints are wired into the skills rather than left to good intentions. Search returns structured listings with **no judicial reasoning**, so full text must be read before any holding is described; and citations must be emitted as the server's own `citation_markdown` string rather than a hand-typed case number. Empty results are reported as empty.

`citation-check` is deliberately modest about itself: a `pass` means the cited case numbers match bundle identities — not that a quote came from the judgment it is attributed to, and not that the reasoning was read correctly.

The bundled MCP server (`https://tlr.dr-lawbot.com/mcp`) needs a one-time OAuth authorization — approve it via `/mcp`. The REST endpoints behind it need no key, and the skills fall back to those until then.

Wraps [aa0101181514/tw-legal-rag](https://github.com/aa0101181514/tw-legal-rag) (MIT). Query text reaches a third-party endpoint that may log it, so abstract confidential facts to their legal issue first.

---

## Install

```
/plugin marketplace add reiserwang/reiser-plugins
/plugin install office-cli@reiser-plugins
/plugin install tw-legal-rag@reiser-plugins
```

If the install summary says `Run /reload-plugins to activate.`, run that.

Alternatively, if someone hands you an `office-cli.plugin` file, open it — the desktop app shows the contents and an install button, no repo access needed.

### Private-repo authentication

Because this repo is private, git must be able to authenticate on its own before the marketplace can be added:

```bash
gh auth setup-git                                            # GitHub over HTTPS
git ls-remote https://github.com/reiserwang/reiser-plugins   # should not prompt
```

GitHub `owner/repo` shorthand clones over SSH by default. To prefer HTTPS, set `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.

Background auto-updates for private marketplaces run `git pull` with credential helpers disabled and can fail intermittently. This makes it predictable:

```bash
export CLAUDE_CODE_PLUGIN_KEEP_MARKETPLACE_ON_FAILURE=1   # keep the clone instead of re-cloning
```

…then update manually when you want the latest:

```
/plugin marketplace update reiser-plugins
```

An SSH remote with a key in `ssh-agent` avoids the problem entirely — background pulls then authenticate the same way your own commands do.

---

## Using it

You don't call the skills directly. Describe the deliverable and `house-style` routes it. Some things that work:

```
Build me a board deck on Q3 security posture, ANA Blue, from these notes.
Restyle this deck into Reiser Warm.
Fix the overflowing titles in slides 4-9 of deck.pptx.
Turn this spreadsheet into a KPI workbook on brand.
Draft the quarterly report as a Word document.
```

### First run in a fresh session

The `officecli` binary is not preinstalled. Say **"set up officecli"** — or just start a task and the skill will handle it. Two traps it exists to avoid:

- The documented curl installer (`d.officecli.ai/install.sh`) returns **403** in the cloud sandbox, as do GitHub Releases. The npm registry works.
- `npm install -g officecli` installs the **wrong product** — an unrelated AI TUI. The correct package is `@officecli/officecli`.

### Starting a deck from a template

The fastest and most faithful route, because it inherits the master, theme and all 19 layouts:

```bash
bash plugins/office-cli/skills/officecli-setup/scripts/ocbuild.sh \
     --from plugins/office-cli/skills/house-style/templates/ana-blue/ana-blue.pptx \
     deck.pptx build.json
```

`build.json` is a JSON array of `{"command": …}` items applied in one atomic pass; the
template is copied, never opened for writing. Rebuilding is an edit to that file. Shape of
the array and the single-command equivalents: `skills/officecli-setup/SKILL.md`.

Layout names, placeholder indices and exact coordinates are in `skills/house-style/references/layouts.md`.

### Filling in the placeholders

The templates carry **no** organisation or product language by design. Footers and covers ship placeholders you must replace:

| Placeholder | Fill with |
|---|---|
| `{{ORG}}` | the organisation name as it appears in the footer |
| `{{UNIT}}` | the issuing department or unit |
| `{{DECK_TITLE}}` / `{{DECK_TITLE_EN}}` | the title, 中文 and English |
| `{{CLASSIFICATION}}` | the handling marking, if the deliverable carries one |

A delivered file still containing `{{` is a defect. Check before you send:

```bash
officecli view deck.pptx text | grep '{{' && echo "PLACEHOLDERS LEFT"
```

### Before you send anything

```bash
officecli view  deck.pptx issues                              # overflow, low contrast, stale fields
officecli view  deck.pptx screenshot --grid --out contact.png # then actually look at it
officecli close deck.pptx                                     # flush, or you deliver the pre-edit file
```

That middle step matters more than it sounds: grid drift and overflowing text boxes are invisible in the document model and obvious in an image.

### One rule about the template files

**Never open a shipped template in PowerPoint.** A re-save re-injects revision-tracking parts and stamps the editor's name into `docProps/core.xml`. Copy the file first, then edit the copy.

---

## Where the documentation lives

```
plugins/office-cli/skills/house-style/
├── SKILL.md                 pick a template, pick a pipeline, the non-negotiables
├── references/
│   ├── grid.md              canvas, margins, column arithmetic, vertical rhythm
│   ├── layouts.md           all 19 layouts, every shape, exact coordinates
│   ├── pipelines.md         template copy · deck-design/deck-build · Word & Excel
│   ├── contrast.md          the contrast gate and the per-template traps
│   └── contrast-matrix.md   generated — every ratio in every palette
├── scripts/
│   ├── contrast.py          regenerates the matrix; --check verifies tokens
│   ├── build_layout_catalogue.py   rebuilds every layout catalogue
│   ├── check_deck.py · check_doc.py · check_book.py   the per-format gates
│   ├── house_prose.py       shared term-drift and AI-register lists
│   ├── slop_check.py        tells of a generated-looking deck
│   └── test_checks.py       self-check for the gates
└── templates/
    ├── README.md            how to add another template
    ├── ana-blue/            TEMPLATE.md · palette.md · theme.json · ana-blue.pptx
    ├── yukima/              TEMPLATE.md · palette.md · theme.json · yukima.pptx
    ├── reiser-warm/         TEMPLATE.md · palette.md · theme.json · reiser-warm.pptx
    ├── sks-dark/            TEMPLATE.md · palette.md · theme.json · sks-dark.pptx
    └── sks-blue/            TEMPLATE.md · palette.md · theme.json · theme.dark.json
                             sks-blue.pptx · sks-blue-dark.pptx
```

Read `SKILL.md`, then exactly one `TEMPLATE.md`. Everything else loads on demand.

---

## Repo layout

```
reiser-plugins/
├── .claude-plugin/
│   └── marketplace.json        # the catalog — every plugin must be listed here
├── plugins/
│   ├── office-cli/
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/
│   │       ├── house-style/    # router + shared references + templates/<name>/
│   │       ├── officecli-setup/
│   │       ├── pptx-cli/
│   │       ├── docx-cli/
│   │       └── xlsx-cli/
│   └── tw-legal-rag/
│       ├── .claude-plugin/plugin.json
│       ├── .mcp.json           # tlr remote MCP server
│       └── skills/
│           ├── judgment-research/
│           └── citation-check/
├── README.md
└── README.zh-TW.md
```

`metadata.pluginRoot` is set to `./plugins`, so plugin `source` values are bare directory names rather than full relative paths.

---

## Releasing a change

Users only receive an update when the **version field changes** — pushing edited files alone will not reach anyone.

1. Edit files under `plugins/<name>/`.
2. Bump `version` in **both** `plugins/<name>/.claude-plugin/plugin.json` and the matching entry in `.claude-plugin/marketplace.json`. Keep them equal; a mismatch is the most common cause of "my change didn't ship".
3. Validate: `claude plugin validate .` from the repo root.
4. If a template `.pptx` changed, open it and confirm the layout count, layout names and theme name, then run `python3 scripts/contrast.py --check` and the leak check below.
5. Commit and push.
6. Users run `/plugin marketplace update reiser-plugins`.

### Packaging a standalone `.plugin`

To hand the plugin to someone without repo access:

```bash
cd plugins/office-cli
zip -rq /tmp/office-cli.plugin . -x "*.DS_Store"
```

The archive root must contain `.claude-plugin/plugin.json` — no wrapper folder.

### Leak check

Run this before any release, and always before changing repository visibility. Replace the pattern with your own organisation, unit and product names.

```bash
PAT='your-org|your-unit|your-product'

grep -rniE "$PAT" --include='*.md' --include='*.json' .

for f in $(find . -name '*.pptx'); do
  d=$(mktemp -d); unzip -qo "$f" -d "$d"
  grep -rl --include='*.xml' --include='*.rels' -iE "$PAT" "$d" && echo "LEAK in $f"
  grep -o '<cp:lastModifiedBy>[^<]*' "$d/docProps/core.xml"
  rm -rf "$d"
done
```

The `lastModifiedBy` line is the one people forget. It is how a personal name gets into a "de-identified" template.

---

## Adding another plugin

```bash
mkdir -p plugins/new-plugin/.claude-plugin
# write plugins/new-plugin/.claude-plugin/plugin.json
```

Then add an entry to the `plugins` array in `.claude-plugin/marketplace.json` — a plugin directory that isn't listed there is invisible to the marketplace.

---

## Maintenance note

`office-cli` carries no snapshot of the upstream OfficeCLI documentation. `officecli help <format> <element>` serves the schema and `officecli load_skill <name>` serves upstream's own skills, both from the installed binary, so neither can drift. When bumping the plugin version, re-run `python3 plugins/office-cli/skills/house-style/scripts/test_checks.py` and `bash plugins/office-cli/skills/officecli-setup/scripts/setup.sh` against the new binary.

`office-cli` wraps [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI), Apache-2.0. See `LICENSE-officecli.txt` and `NOTICE-officecli.txt`.

Verified against officecli **1.0.147**.
