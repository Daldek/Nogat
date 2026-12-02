# Plan: social preview images of every project, for LinkedIn and GitHub

Approved: pending.

Status: draft of 2026-12-02 for the author's approval; nothing outside Nogat's branch `feat/og-images` has started. The images are drafts too: `design/social/<project>/`, rendered by `uv run scripts/ecosystem.py social`, with a contact sheet and mocks in `design/social/review/` (not committed; the command writes them). Facts were checked on 2026-12-02: the members' `main` (their `v0.7.0` tags), their branches `hotfix/english-identifiers` (Hydrolog's GUI work on `wip/english-identifiers-gui`), the deployed hosts with `curl`, and the platforms' own documentation.

Requirements: DEV-15.3 (visual identity, the project's mark), DEV-15.4 and DEV-18.1 (`[nogat] gui` of `nogat.toml`), DEV-15.6 (copies of Nogat's files), DEV-15.7 (public GUIs), DEV-17.5 and DEV-3.4 (each project in its own session and branch), DEV-17.2 (decisions as ADRs), REL-2.4 and REL-6.4 (patches), HUB-4.8 (a script's errors), ECO-055 (one family of GUIs), ECO-079 (an operator's instance). Related: `2026-12-02-english-identifiers.md`, whose patch branches this plan joins.

## The author's request (2026-12-02)

Social preview images for every project of the ecosystem, as a priority: they must look right on LinkedIn and on GitHub. The projects are Nogat, Kartograf, Obserwator, Hydrolog, Hydrograf, Archiwista, Retman and Hydraulik. No repository has an image now: no page serves `og:image`, and GitHub's `usesCustomOpenGraphImage` is false for all eight.

## Goal

1. **One design, two files per project.** `og-image.png` (1200 × 630) for a page's `og:image`, and `github-social-preview.png` (1280 × 640) for the repository's Settings. Each under 1 MB, its text readable at 400 px wide.
2. **One family.** Nogat's tokens and marks, each project's own accent, „Nogat ecosystem” on every image.
3. **Every public GUI serves the Open Graph tags** with an absolute `og:image`, so a link to it on LinkedIn shows the project's card.
4. **Every repository shows its image** when linked, uploaded by the author by hand.

## Facts (checked on 2026-12-02)

### The platforms

- **LinkedIn** („Make your website shareable on LinkedIn”, https://www.linkedin.com/help/linkedin/answer/a521928, read 2026-12-02):
  - the tags that „must exist”: `og:title`, `og:image`, `og:description` and `og:url`. `og:type` is not among them; the Open Graph protocol requires it (https://ogp.me/#metadata), so the pages carry it too;
  - the image: „Max file size: 5 MB”, „Minimum image dimensions: 1200 (w) x 627 (h) pixels”, „Recommended ratio: 1.91:1”; „Images less than 401 pixels wide display as a thumbnail image”;
  - „your website may be blocking us from pulling the image or the image may be located on a protected directory or website”: the page and the image must answer a crawler without a login;
  - the brief's 1200 × 630 is right: 1.905:1, above the minimum height. The brief's „recommended 1200×627” is LinkedIn's minimum, not a recommendation.
  - Post Inspector (https://www.linkedin.com/post-inspector/) needs a LinkedIn login; it fetches the page again, which refreshes the card for new posts only.
- **GitHub** („Customizing your repository's social media preview”, https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview, read 2026-12-02):
  - „a PNG, JPG, or GIF file under 1 MB”; „at least 640 by 320 pixels (1280 by 640 pixels for best display)”; a solid background is recommended over transparency;
  - uploaded in Settings → Social preview → Edit → „Upload an image…”;
  - **no API sets it.** GraphQL's `Repository` only reads `openGraphImageUrl` and `usesCustomOpenGraphImage`; `UpdateRepositoryInput` has no image field (the public schema, https://docs.github.com/public/fpt/schema.docs.graphql, read 2026-12-02). The REST description (https://github.com/github/rest-api-description, `api.github.com.json` of `main`) names no social preview or Open Graph endpoint. So each upload is the author's, by hand.
- **The two ratios.** GitHub's 2:1 shown in a 1.91:1 card (LinkedIn, given a repository's link) loses about 29 px at each side; LinkedIn's 1.91:1 cropped to 2:1 loses 15 px at top and bottom. Content in a centred 1040 × 500 box survives both.

### The drafts on this branch

- `uv run scripts/ecosystem.py social [--project P] [--no-review]` (`scripts/social.py`) fills `design/social/social-image.html` per project and renders it with Playwright's Chromium, at device scale 1:
  - colours from `design/tokens.css` in its dark theme (`--bg` `#0d1117`, `--text`, `--text-2`, `--line-2`) and the project's `--tool-<name>`;
  - the project's mark from `design/marks/` at 196 px, Nogat's mark beside „Nogat ecosystem”;
  - the motif: contour lines around a summit (geodata) and three waves in the accent (water, as every mark draws it);
  - Lato 2.015 Regular and Bold, vendored unmodified in `design/fonts/` with `OFL.txt` (Reserved Font Name „Lato”, so the files are not subset), inlined as data URLs: the page loads nothing.
- The command refuses (`validation_error`) a tagline over two lines or text outside the box (`text_overflow`), and a file of 1 MB or more (`image_too_large`). A second run gives identical bytes.
- **Sizes** (bytes):

| Project | `og-image.png` 1200 × 630 | `github-social-preview.png` 1280 × 640 | Tagline |
|---|---|---|---|
| Nogat | 260,196 | 275,413 | Shared standards, registry and map of the hydrology tools |
| Kartograf | 280,847 | 300,442 | Polish and Czech geodata: DEM, imagery, land cover, soil |
| Obserwator | 300,877 | 321,272 | Hydro-meteo data of IMGW-PIB and ČHMÚ, with PMAXTP |
| Hydrolog | 289,085 | 307,753 | Hydrologic calculations: tc, SCS-CN, hydrographs, routing |
| Hydrograf | 295,495 | 314,925 | Watershed delineation and design hydrographs on the web |
| Archiwista | 293,878 | 314,362 | Browse and manage Kartograf and Obserwator data stores |
| Retman | 277,613 | 294,141 | Polish natural-language commands over the hydrology tools |
| Hydraulik | 291,050 | 310,540 | SFINCS flood models from terrain and design rain |

  Hydraulik's images carry a „Research” badge: its status in `ecosystem.yaml`.
- **Logos.** Every project's mark is `design/marks/<name>.svg`, and four GUIs use it as their favicon: Obserwator, Hydrolog and Kartograf from their copy `nogat/marks/`, Hydrograf as `frontend/img/hydrograf.svg` (byte-identical). Archiwista's favicon `src/archiwista/web/favicon.svg` is its own indigo stack, not the kit's mark (DEV-15.3 asks for the mark): the images use the kit's mark (open question 4). Retman, Hydraulik and Nogat have no site and no logo beyond their mark.

### The members' pages

Every GUI reads the deployment's `[nogat] gui` table, its public addresses by registry name (DEV-15.4), and already fills the regulamin's `service_url` from its own entry:

| Member | Start page, how served | Its own address from `[nogat] gui` | Kit copy (served at) |
|---|---|---|---|
| Obserwator | `src/obserwator/gui/web/index.html`, rendered by `Site` (`gui/_page.py:138-201`; route `gui/_app.py:2517`) | `_environment.py:147-166` `gui_addresses()`; `gui/_terms.py:227` | `gui/web/nogat/` (`/nogat/`, also versioned `v/<build>/nogat/`) |
| Hydrolog | `src/hydrolog/gui/web/index.html`, raw by `StaticFiles(html=True)` at `/` (`gui/_app.py:764`) | `_settings.py:353-383` `gui_addresses()`; `gui/_public.py:582` | `gui/web/nogat/` (`/nogat/`) |
| Hydrograf | `frontend/index.html`; nginx sends every `*.html` through the API (`docker/nginx.conf:143-148`), which answers `X-Accel-Redirect` (`backend/api/endpoints/site.py:45-50`); while the API is down nginx sends the raw file (`@page_file`) | `core/config.py:124-133` `deployment_gui()` (`HYDROGRAF_GUI` or `NOGAT_CONFIG`) | `frontend/nogat/` (`/nogat/`) |
| Archiwista | `src/archiwista/web/index.html`, read by the route `/` (`app.py:275-284`), raw | `app.py:186`, `shared_settings.py:28` | `web/nogat/` (`/static/nogat/`) |
| Kartograf | `src/kartograf/gui/web/index.html`, raw by `_WebFiles` at `/` (`gui/app.py:146`; `PAGES` `:45`) | `gui/site.py:42`; `gui/terms.py:39`, `:197` | `gui/web/nogat/` (`/nogat/`) |

- **None has a description or any `og:*` or `twitter:*` tag**; their `<head>` holds the title, the favicon and the stylesheets.
- Each GUI's copy manifest `nogat/nogat.json` lists every copied file with `from` (Nogat's path) and `sha256`, the marks among them (Hydrolog's `main`), so `ecosystem.py drift` sees a copy that lags.
- **This host's deployment** (`~/.config/nogat/nogat.toml`, `NOGAT_CONFIG` of Hydrograf's `.env`, and Archiwista's own `xdg-config/nogat/nogat.toml`) sets `gui = {hydrograf = "https://hydrograf-test.debever.pl/", hydrolog = "https://hydrolog-test.debever.pl/", archiwista = "https://archiwista-test.debever.pl/", obserwator = "https://obserwator-test.debever.pl/"}`. Hydrograf's `.env` also sets `HYDROGRAF_PUBLIC_HOST`, which no code reads.

### The deployed sites (read-only, `curl -A 'LinkedInBot/1.0 (compatible; Mozilla/5.0; Apache-HttpClient +http://www.linkedin.com)'`, 2026-12-02)

| Host | `/` | `/og-image.png` | `robots.txt` | Notes |
|---|---|---|---|---|
| `obserwator-test.debever.pl` | `200`, 6,560 B, title „Obserwator”, favicon and `apple-touch-icon.png`; no `og:*` | `404` | `Disallow: /api/` | Cloudflare; a station's address (`?station=…`) answers `200` with the same page |
| `hydrograf-test.debever.pl` | `200`, 54,505 B, title „Hydrograf — Hub hydrologiczny”; no `og:*` | `200 text/html`: the SPA's fallback (`try_files … /index.html`) | `200 text/html`, the start page again | a wrong `og:image` path answers HTML with `200`, so a check must look at the content type |
| `hydrolog-test.debever.pl` | `200`, 862 B, title „Hydrolog”; no `og:*` | `404` | `404` | `hydrolog-gui.service` on :8070 behind the tunnel, `v0.10.2` |
| `archiwista-test.debever.pl` | **`302` to `green-hill-252d.cloudflareaccess.com/cdn-cgi/access/login/…`** | `302`, the same | `302`, the same | Cloudflare Access covers every path: a crawler gets Access's login, never Archiwista's page |

- Kartograf's GUI is not deployed (no unit; port 8065 is its default).
- Archiwista's own pages need no login: „`/api/*` requires both” the session cookie and its CSRF token (`src/archiwista/security.py:21-22`, `main`), and `/` and the guide are outside `/api/`. So the 302 is Cloudflare Access's alone.
- debever.pl, the author's site, declares `og:image` `https://debever.pl/assets/images/og-image.png` with width, height and alt, and that URL answers `404` (an HTML page): its card has no image today. Outside this plan; told to the author.

### The patch branches being edited (2026-12-02)

| Member | Branch, head | Files of this plan already changed there |
|---|---|---|
| Kartograf | `hotfix/english-identifiers` `d2d2a19c` | `gui/web/index.html`, the kit copy and `nogat/nogat.json` |
| Obserwator | `hotfix/english-identifiers` `7695737` | `gui/_app.py` |
| Hydrolog | `hotfix/english-identifiers` `b8569b6`; the GUI's work on `wip/english-identifiers-gui` `8dc0320` | `gui/_app.py` (on the wip branch) |
| Hydrograf | `hotfix/english-identifiers` `baeb6db` | `backend/api/endpoints/site.py`, `backend/core/terms.py`, `docker/nginx.conf`, `frontend/index.html` |
| Archiwista | `hotfix/english-identifiers` `fb617d4` | `app.py` |

## Design

### Decisions

| ID | Decision | Rejected alternative |
|---|---|---|
| S1 | **One generator in Nogat.** `design/social/social-image.html` and `scripts/social.py`, run as `uv run scripts/ecosystem.py social`. The images are generated files under `design/social/<project>/`, never edited by hand; a project's tagline is changed in `TAGLINES` and the command run again. | A hand-made image per project: eight files drifting apart, and fonts that depend on the machine. |
| S2 | **The design.** Dark (`--bg` of the dark theme): the card stands out in LinkedIn's light feed and in a dark one, and the marks are drawn on that frame. Name 124 px bold, tagline 46 px in at most two lines, „Nogat ecosystem” 30 px, the mark 196 px; contours and waves outside the text. At 400 px wide the tagline is about 15 px. | The light theme: the marks' dark frame would sit on white as a black tile. |
| S3 | **Where the files live.** The source is Nogat's `design/social/`. A GUI copies its own `og-image.png` into its kit copy, `nogat/og-image.png`, listed in its `nogat/nogat.json` with `from: design/social/<name>/og-image.png` and its `sha256`, as it copies its mark. `github-social-preview.png` stays in Nogat only: GitHub keeps the uploaded image, and nothing in a member reads it (open question 3). | The kit's manifest `nogat-kit.json`: it holds the modules every GUI copies whole; an image is per project, as a mark is. A copy of `github-social-preview.png` in every repository: a file no code reads, drifting from the upload. |
| S4 | **An absolute address from `[nogat] gui`.** The server fills the start page's tags at serve time from its own entry in `[nogat] gui` (DEV-15.4), the address it already writes into the regulamin's `service_url`: `og:image` is that address joined with the kit copy's path (`nogat/og-image.png`, Archiwista's `static/nogat/og-image.png`). `og:url` is the same address joined with the request's path and query, so a shared deep link (Obserwator's station addresses, in a published post) stays itself. Without an entry the server leaves out `og:url`, `og:image` and its sub-properties, and keeps the rest. | The request's `Host`: a local `gui serve` answers `127.0.0.1`, and a header the client sends is no address to publish. An address in the HTML: wrong for any other deployment (ECO-079). A relative `og:image`: the protocol and LinkedIn take an absolute URL. A new setting: `[nogat] gui` holds the address already. |
| S5 | **The tags** of every GUI's start page: `<meta name="description">`, `og:type` `website`, `og:site_name` (the project's name), `og:title`, `og:description`, `og:url`, `og:image`, `og:image:type` `image/png`, `og:image:width` 1200, `og:image:height` 630, `og:image:alt`, and `twitter:card` `summary_large_image`. The text fields are the image's own name and tagline (open question 2). The guide and the regulamin carry none. | Tags on every page: the guide and the regulamin are not what one shares. |
| S6 | **Archiwista behind Cloudflare Access.** Archiwista serves the tags like every GUI, so any public instance has them; archiwista-test stays behind Access, and a link to it on LinkedIn shows Access's login, as it does today (open question 1). | A bypass policy of Access for `/` and `/static/nogat/og-image.png`: it opens the start page to everyone, a decision of the author's, not of this plan. |
| S7 | **The record.** A new rule of DEV §15 and a new decision, ECO-1NN, each numbered when it lands: the next free numbers are 15.18 and 102 (no branch of Nogat uses them on 2026-12-02). Both go into standard 1.7 with the round's other changes. | — |

### The standard's change (draft)

- **The new rule of DEV §15** [proposed]: „A public GUI's start page carries the Open Graph tags: `og:type` `website`, `og:site_name`, `og:title`, `og:description`, `og:url`, `og:image` with `og:image:type`, `og:image:width`, `og:image:height` and `og:image:alt`, `twitter:card` `summary_large_image` and a `description`. The image is the project's `og-image.png` from Nogat `design/social/`, copied into the GUI's copy of Nogat's files (DEV-15.6). The server fills `og:image` and `og:url` from the GUI's own address in `[nogat] gui` (DEV-15.4), `og:url` with the request's path and query; without that address it leaves both out. A repository's social preview is its `github-social-preview.png` from the same folder, uploaded by hand.” *Why:* a link to a tool on LinkedIn or GitHub shows the tool, not a bare address (ECO-1NN).
- **ECO-1NN** [proposed], *Social preview images from one design*:
  - *Decision:* S1 to S6.
  - *Why:* the author's request of 2026-12-02; no page served `og:image` and no repository had a preview.
  - *Rejected:* the alternatives of S1, S3 and S4.
  - *Consequence:* the new rule of DEV §15; `design/social/`, `design/fonts/`; `ecosystem.py social`; each GUI's start page, server and kit copy; eight uploads by hand.
- `design/README.md`: the row of `design/social/` and `design/fonts/` (on this branch), and the tags' block as the new rule's reference (step N1).

## Steps

Each member's step joins its patch branch of the English identifiers round **after that branch's own agent has finished** (its steps K1, O1, H1, HG1 and A1), so the tags deploy with D1 to D4. Each step is its own session under the member's `CLAUDE.md` (DEV-3.4, DEV-17.5) with an ADR or an erratum to its GUI's ADR (DEV-17.2), and changes the files of the table only.

| # | Project, branch | Files | Depends on | Verified by |
|---|---|---|---|---|
| N0 | Nogat, `feat/og-images` (this branch) | `scripts/social.py`, `scripts/ecosystem.py` (`social`), `design/social/`, `design/fonts/`, `tests/browser/test_social.py`, this plan, `design/README.md`, `CLAUDE.md`, CHANGELOG, PROGRESS | — | Test 1; the gate |
| N1 | Nogat, `feat/og-images` after `Approved:` | the new rule of DEV §15, ECO-1NN, the changelog of 1.7 in `standards/README.md`; the tags' block in `design/README.md`; the images again if the author changes a tagline | `Approved:` | `ecosystem.py standard`; the gate |
| K1s | Kartograf, `hotfix/english-identifiers` | `src/kartograf/gui/web/index.html` (the tags, their two addresses filled at serve time), `gui/app.py` and `gui/site.py` (the start page rendered with the address of `[nogat] gui`), `gui/web/nogat/og-image.png`, `gui/web/nogat/nogat.json`; a test; CHANGELOG | K1 done, N1 | Tests 2–3 |
| O1s | Obserwator, `hotfix/english-identifiers` | `src/obserwator/gui/web/index.html`, `gui/_page.py` (`Site.index` fills the tags), `gui/_app.py` (passes the address to `Site`), `gui/web/nogat/og-image.png`, `gui/web/nogat/nogat.json`; a test; CHANGELOG | O1 done, N1 | Tests 2–4 |
| H1s | Hydrolog, its GUI's branch of the round (`wip/english-identifiers-gui` → `hotfix/english-identifiers`) | `src/hydrolog/gui/web/index.html`, `gui/_app.py` (a route for `/` and `/index.html` before the static mount, filled from `gui_addresses()`), `gui/web/nogat/og-image.png`, `gui/web/nogat/nogat.json`; a test; CHANGELOG | H1 done, N1 | Tests 2–3 |
| HG1s | Hydrograf, `hotfix/english-identifiers` | `backend/api/endpoints/site.py` (`/index.html` answered filled from memory, as the regulamin, with `deployment_gui()`), `frontend/index.html`, `frontend/nogat/og-image.png`, `frontend/nogat/nogat.json`; `docker/nginx.conf` unchanged (every `*.html` already passes through the API); a test; CHANGELOG | HG1 done, N1 | Tests 2–3, 5 |
| A1s | Archiwista, `hotfix/english-identifiers` | `src/archiwista/web/index.html`, `app.py` (the route `/` fills the tags), `web/nogat/og-image.png`, `web/nogat/nogat.json`; a test; CHANGELOG | A1 done, N1 | Tests 2–3 |
| D | the round's D1–D4 | nothing of its own: the tags ship with each member's patch | R1 of the round | Acceptance 1–2 |
| G | the author, by hand, once per repository | Settings → Social preview → Edit → Upload: `design/social/<name>/github-social-preview.png` for Nogat, Kartograf, Obserwator, Hydrolog, Hydrograf, Archiwista, Retman and Hydraulik | N1 (the final images) | Acceptance 3 |

Retman, Hydraulik and Nogat have no site: only step G concerns them.

## Tests

1. **Nogat** (`tests/browser/test_social.py`): each file has its platform's size, 1200 × 630 and 1280 × 640, under 1 MB; a tagline longer than two lines is refused with `text_overflow` and writes nothing; a project without a tagline is refused.
2. **Each GUI, with `[nogat] gui` naming it:** the start page carries every tag of the new rule, `og:image` absolute under the configured address, and `og:url` that address with the request's path and query.
3. **Each GUI, without its address:** the page has no `og:url` and no `og:image`, and the other tags.
4. **Obserwator:** a station's address keeps its query in `og:url`, escaped.
5. **Hydrograf:** with the API down, nginx's `@page_file` sends the raw `index.html`, which carries no unfilled field.

## Acceptance

1. `curl -A 'LinkedInBot/1.0 (compatible; Mozilla/5.0; Apache-HttpClient +http://www.linkedin.com)'` on obserwator-test, hydrograf-test and hydrolog-test: `200`, every tag, `og:image` answering `200 image/png` of 1200 × 630 (for Hydrograf the content type matters: its fallback answers HTML with `200`).
2. LinkedIn's Post Inspector (https://www.linkedin.com/post-inspector/, the author's login) on the same three addresses and on one Obserwator station address: the card shows the image, the title and the host, and „Inspect” refreshes LinkedIn's cache.
3. GitHub: each repository's Settings shows the uploaded image; `usesCustomOpenGraphImage` is true for all eight (GraphQL, read-only), and a repository's link on LinkedIn shows its card (Post Inspector).
4. archiwista-test: as open question 1 decides.

## Risks

- **LinkedIn caches a card** and keeps it in posts already published; Post Inspector refreshes it for new posts. A changed image keeps its URL, so an old card lingers until the page is inspected again.
- **Hydrograf's SPA fallback** turns a wrong image path into a `200 text/html`; Acceptance 1 checks the content type.
- **The patch branches are being edited now.** The steps wait for each branch's own agent (Steps), and change only their table's files; `index.html` and the servers are the files both touch, so each step rebases on its branch's final head.
- **A patch that adds a feature.** The tags add no public name and change no behaviour a client relies on; the round ships them as patches by the coordinator's direction (open question 5).
- **The fonts are 1.3 MB of the repository**, kept whole because Lato's licence reserves its name for unmodified files.

## Open questions

1. **archiwista-test behind Cloudflare Access.** A crawler gets Access's login on every path, so a link to it on LinkedIn has no card.
   - *Recommended:* keep Access as it is (S6). Archiwista serves the tags all the same, for any public instance, and its repository's GitHub preview is the card to share.
   - The alternative: an Access bypass for `/` and `/static/nogat/og-image.png`, opening the start page (no data: the API keeps its session) to everyone.
2. **The language of `og:title` and `og:description`.** The pages are Polish (`lang="pl"`); the images are English, as asked.
   - *Recommended:* English, the image's own name and tagline, so the card and its image say the same thing.
   - The alternative: Polish text beside the English image, as debever.pl's tags are Polish.
3. **A copy of `github-social-preview.png` in each repository?**
   - *Recommended:* no (S3); Nogat's `design/social/` is the one source and GitHub keeps the upload.
4. **Archiwista's favicon** is its own indigo stack, not its kit mark (`design/marks/archiwista.svg`), against DEV-15.3. The images use the mark.
   - *Recommended:* the images as drafted; Archiwista's favicon follows the mark in its next minor (a `request` issue, DEV-17.5), not in this patch.
5. **Patches or the next minor?** The brief folds the tags into the `v0.7.1` patches, deployed with D1–D4.
   - *Recommended:* the patches, as the brief says (Risks).
6. **The taglines** (the table under „The drafts on this branch”), shortened from each `summary` of `ecosystem.yaml`. Changed in `scripts/social.py`'s `TAGLINES`, then `uv run scripts/ecosystem.py social`.
7. **The design** (S2): the dark card, the contours and the waves; the review sheets show it at full size, in LinkedIn's feed at 552 px and in small thumbnails.
