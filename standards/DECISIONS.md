# Ecosystem standard decisions

Decision log for the shared standard (1.x). Each entry records what was
decided, why, and which alternatives were rejected. Requirements that follow
from a decision live in the topic documents; this file explains the reasons.
Entries changed by a later decision carry an "Amended by" line.

Status values: `accepted`, `amended` (still valid, changed by a later entry),
`superseded`.

| ID | Title | Status | Date |
|---|---|---|---|
| [ECO-001](#eco-001-nogat-is-the-ecosystem-hub) | Nogat is the ecosystem hub | amended by ECO-036 | 2026-10-19 |
| [ECO-002](#eco-002-machine-readable-registry-ecosystemyaml) | Machine-readable registry `ecosystem.yaml` | amended by ECO-034 | 2026-10-19 |
| [ECO-003](#eco-003-scope-eight-projects-basichydraulic-excluded) | Scope: eight projects, BasicHydraulic excluded | amended by ECO-094, ECO-095, ECO-105, ECO-106, ECO-110, ECO-120 | 2026-10-19 |
| [ECO-004](#eco-004-standard-v20-is-rewritten-from-practice) | Standard v2.0 is rewritten from practice | amended by ECO-056 | 2026-10-19 |
| [ECO-005](#eco-005-english-everywhere-polish-only-in-the-end-user-interface) | English everywhere, Polish only in the end-user interface | accepted | 2026-10-19 |
| [ECO-006](#eco-006-single-author-identity-no-ai-attribution) | Single author identity, no AI attribution | amended by ECO-038 | 2026-10-19 |
| [ECO-007](#eco-007-one-off-history-rewrite) | One-off history rewrite | accepted | 2026-10-19 |
| [ECO-008](#eco-008-main-and-develop-in-every-repository) | `main` and `develop` in every repository | accepted | 2026-10-19 |
| [ECO-009](#eco-009-ruff-for-formatting-and-linting) | Ruff for formatting and linting | accepted | 2026-10-19 |
| [ECO-010](#eco-010-mypy-as-the-only-type-checker) | mypy as the only type checker | amended by ECO-033 | 2026-10-19 |
| [ECO-011](#eco-011-src-layout) | `src` layout | amended by ECO-036, ECO-094 | 2026-10-19 |
| [ECO-012](#eco-012-uv-and-lock-files) | uv and lock files | amended by ECO-037 | 2026-10-19 |
| [ECO-013](#eco-013-progress-holds-current-state-history-is-archived) | PROGRESS holds current state, history is archived | amended by ECO-039, ECO-116 | 2026-10-19 |
| [ECO-014](#eco-014-claudemd-for-developers-agentsmd-for-users) | CLAUDE.md for developers, AGENTS.md for users | accepted | 2026-10-19 |
| [ECO-015](#eco-015-shared-error-registry) | Shared error registry | accepted | 2026-10-19 |
| [ECO-016](#eco-016-ecosystem-dependencies-pinned-to-released-versions) | Ecosystem dependencies pinned to released versions | amended by ECO-034 | 2026-10-19 |
| [ECO-017](#eco-017-agent-first-design) | Agent-first design | accepted | 2026-10-19 |
| [ECO-018](#eco-018-mcp-tool-names-carry-a-project-prefix) | MCP tool names carry a project prefix | accepted | 2026-10-19 |
| [ECO-019](#eco-019-cli-errors-go-to-the-last-line-of-stderr) | CLI errors go to the last line of stderr | accepted | 2026-10-19 |
| [ECO-020](#eco-020-breaking-changes-are-acceptable-during-adoption) | Breaking changes are acceptable during adoption | accepted | 2026-10-19 |
| [ECO-021](#eco-021-publish-to-pypi-then-conda-forge) | Publish to PyPI, then conda-forge | amended by ECO-035 | 2026-10-19 |
| [ECO-022](#eco-022-common-distribution-name-pattern) | Common distribution name pattern | accepted: `nogat-` | 2026-10-20 |
| [ECO-023](#eco-023-commit-messages-in-english) | Commit messages in English | accepted | 2026-10-19 |
| [ECO-024](#eco-024-registry-records-exchanged-data) | Registry records exchanged data | amended by ECO-034 | 2026-10-20 |
| [ECO-025](#eco-025-coordinated-releases-form-a-verified-release-set) | Coordinated releases form a verified release set | amended by ECO-035, ECO-037 | 2026-10-20 |
| [ECO-026](#eco-026-nogat-is-the-users-installable-environment) | Nogat is the users' installable environment | amended by ECO-037 | 2026-10-20 |
| [ECO-027](#eco-027-nogat-drops-its-legacy-script-collection) | Nogat drops its legacy script collection | accepted | 2026-10-20 |
| [ECO-028](#eco-028-one-user-environment-for-all-tools) | One user environment for all tools | amended by ECO-033, ECO-121 | 2026-10-20 |
| [ECO-029](#eco-029-automated-dependency-updates-and-audit) | Automated dependency updates and audit | amended by ECO-040 | 2026-10-20 |
| [ECO-030](#eco-030-protected-branches-require-green-ci-only) | Protected branches require green CI only | amended by ECO-037 | 2026-10-20 |
| [ECO-031](#eco-031-external-contributors-keep-their-identity) | External contributors keep their identity | amended by ECO-038 | 2026-10-20 |
| [ECO-032](#eco-032-small-explicit-support-policy) | Small, explicit support policy | superseded by ECO-035 | 2026-10-20 |
| [ECO-033](#eco-033-zen-of-nogat-and-one-way-to-write-a-rule) | Zen of Nogat and one way to write a rule | amended by ECO-046 | 2026-10-20 |
| [ECO-034](#eco-034-the-registry-holds-structure-only) | The registry holds structure only | accepted | 2026-10-20 |
| [ECO-035](#eco-035-minimal-support-and-three-channels) | Minimal support and three channels | amended by ECO-097 | 2026-10-20 |
| [ECO-036](#eco-036-three-profiles-tool-app-hub) | Three profiles: tool, app, hub | accepted | 2026-10-20 |
| [ECO-037](#eco-037-one-release-path) | One release path | accepted | 2026-10-20 |
| [ECO-038](#eco-038-commits-are-checked-once-on-entry-to-develop) | Commits are checked once, on entry to develop | amended by ECO-049 | 2026-10-20 |
| [ECO-039](#eco-039-one-planning-document-one-request-list-short-progress) | One planning document, one request list, short PROGRESS | amended by ECO-043, ECO-116 | 2026-10-20 |
| [ECO-040](#eco-040-dependabot-for-actions-audit-informs) | Dependabot for actions, audit informs | accepted | 2026-10-20 |
| [ECO-041](#eco-041-hydraulik-stays-mit-sfincs-is-not-distributed) | Hydraulik stays MIT; SFINCS is not distributed | amended by ECO-115 | 2026-10-20 |
| [ECO-042](#eco-042-agent-facing-text-follows-the-channel) | Agent-facing text follows the channel | accepted | 2026-10-21 |
| [ECO-043](#eco-043-needs-between-projects-are-github-issues) | Needs between projects are GitHub issues | accepted | 2026-10-21 |
| [ECO-044](#eco-044-nogats-tooling-reports-errors-by-the-registry) | Nogat's tooling reports errors by the registry | accepted | 2026-10-21 |
| [ECO-045](#eco-045-precedence-of-conflicting-requirements) | Precedence of conflicting requirements | accepted | 2026-10-21 |
| [ECO-046](#eco-046-the-standard-is-tagged-when-published) | The standard is tagged when published | amended by ECO-056 | 2026-10-21 |
| [ECO-047](#eco-047-plan-approval-is-a-line-in-the-plan) | Plan approval is a line in the plan | accepted | 2026-10-21 |
| [ECO-048](#eco-048-nogats-agentsmd-routes-and-links) | Nogat's AGENTS.md routes and links | accepted | 2026-10-21 |
| [ECO-049](#eco-049-hotfix-commits-are-checked-on-entry-to-main) | Hotfix commits are checked on entry to main | accepted | 2026-10-21 |
| [ECO-050](#eco-050-agent-documents-have-canonical-schemas-in-nogat) | Agent documents have canonical schemas in Nogat | amended by ECO-058, ECO-075, ECO-106 | 2026-10-21 |
| [ECO-051](#eco-051-one-data-output-convention) | One data-output convention | accepted | 2026-10-24 |
| [ECO-052](#eco-052-the-routing-table-is-registry-data) | The routing table is registry data | amended by ECO-094, ECO-106, ECO-115, ECO-131 | 2026-10-25 |
| [ECO-053](#eco-053-development-versions-of-a-pinned-producer-and-tests-in-a-wheel) | Development versions of a pinned producer, and tests in a wheel | accepted | 2026-10-25 |
| [ECO-054](#eco-054-projects-belong-to-archiwista) | Projects belong to Archiwista | amended by ECO-059, ECO-074 | 2026-10-31 |
| [ECO-055](#eco-055-one-visual-identity-for-every-gui) | One visual identity for every GUI | amended by ECO-079 | 2026-11-01 |
| [ECO-056](#eco-056-numbers-count-from-main) | Numbers count from main | accepted | 2026-11-03 |
| [ECO-057](#eco-057-imgwtools-becomes-obserwator) | IMGWTools becomes Obserwator | accepted | 2026-11-03 |
| [ECO-058](#eco-058-guis-link-to-each-other-and-hand-off-one-way) | GUIs link to each other and hand off one way | amended by ECO-095, ECO-120 | 2026-11-12 |
| [ECO-059](#eco-059-station-data-raw-in-archiwista-harmonized-in-obserwator-computed-by-hydrolog) | Station data: raw in Archiwista, harmonized in Obserwator, computed by Hydrolog | amended by ECO-084, ECO-095, ECO-113 | 2026-11-13 |
| [ECO-060](#eco-060-every-product-carries-the-providers-attribution) | Every product carries the providers' attribution | amended by ECO-064, ECO-065, ECO-068, ECO-082, ECO-084, ECO-086, ECO-087, ECO-092, ECO-094, ECO-100, ECO-104, ECO-136, ECO-138 | 2026-11-13 |
| [ECO-061](#eco-061-every-gui-serves-one-regulamin-from-nogats-template) | Every GUI serves one regulamin from Nogat's template | amended by ECO-062, ECO-070, ECO-079, ECO-101 | 2026-11-13 |
| [ECO-062](#eco-062-public-guis-no-sign-in-no-stored-ip-addresses-regulamin-10) | Public GUIs: no sign-in, no stored IP addresses, regulamin 1.0 | amended by ECO-063, ECO-066, ECO-070, ECO-079 | 2026-11-13 |
| [ECO-063](#eco-063-regulamin-10-after-its-review-no-ip-address-in-any-log) | Regulamin 1.0 after its review: no IP address in any log | amended by ECO-066 | 2026-11-13 |
| [ECO-064](#eco-064-one-compact-strip-of-provider-lines-per-gui-view) | One compact strip of provider lines per GUI view | amended by ECO-065, ECO-068, ECO-070, ECO-080, ECO-087, ECO-092, ECO-100, ECO-104 | 2026-11-13 |
| [ECO-065](#eco-065-products-link-the-providers-terms-and-never-restate-them) | Products link the providers' terms and never restate them | amended by ECO-104 | 2026-11-13 |
| [ECO-066](#eco-066-one-logging-convention-for-every-server-without-root) | One logging convention for every server, without root | amended by ECO-106, ECO-125 | 2026-11-13 |
| [ECO-067](#eco-067-one-admin-panel-for-every-gui) | One admin panel for every GUI | amended by ECO-098, ECO-117, ECO-121 | 2026-11-13 |
| [ECO-068](#eco-068-regulamin-10-corrected-in-place-gugik-isric-and-čúzk-lines) | Regulamin 1.0 corrected in place; GUGiK, ISRIC and ČÚZK lines | amended by ECO-138 | 2026-11-13 |
| [ECO-069](#eco-069-info-texts-of-a-gui) | Info texts of a GUI | accepted | 2026-11-14 |
| [ECO-070](#eco-070-the-regulamin-link-in-the-menu-the-rail-and-the-welcome-window) | The regulamin link in the menu, the rail and the welcome window | accepted | 2026-11-14 |
| [ECO-071](#eco-071-processing-lines-never-name-the-processing) | Processing lines never name the processing | accepted | 2026-11-14 |
| [ECO-072](#eco-072-everything-is-version-1-until-the-first-release) | Everything is version 1 until the first release | accepted | 2026-11-14 |
| [ECO-073](#eco-073-long-jobs-run-outside-the-agents-session) | Long jobs run outside the agent's session | amended by ECO-125 | 2026-11-15 |
| [ECO-074](#eco-074-the-author-names-the-members-of-a-release-set) | The author names the members of a release set | accepted | 2026-11-15 |
| [ECO-075](#eco-075-the-catalog-summary-is-its-own-document) | The catalog summary is its own document | accepted | 2026-11-15 |
| [ECO-076](#eco-076-nogat-starts-at-010) | Nogat starts at 0.1.0 | accepted | 2026-11-16 |
| [ECO-077](#eco-077-verify-candidate-runs-an-app-on-its-own-lock) | verify-candidate runs an app on its own lock | accepted | 2026-11-16 |
| [ECO-078](#eco-078-formulas-are-declared-once-checked-at-their-limits-and-verified) | Formulas are declared once, checked at their limits and verified | amended by ECO-106 | 2026-11-18 |
| [ECO-079](#eco-079-an-operators-instance-its-name-and-logo-beside-the-mark-its-own-regulamin) | An operator's instance: its name and logo beside the mark, its own regulamin | accepted | 2026-11-21 |
| [ECO-080](#eco-080-the-sources-strip-folds-to-one-line-on-a-phone) | The sources strip folds to one line on a phone | accepted | 2026-11-21 |
| [ECO-081](#eco-081-the-kit-becomes-110-with-nogat-020) | The kit becomes 1.1.0 with Nogat 0.2.0 | accepted | 2026-11-21 |
| [ECO-082](#eco-082-providers-named-by-their-national-acronyms-two-attribution-columns-in-a-csv) | Providers named by their national acronyms; two attribution columns in a CSV | accepted | 2026-11-21 |
| [ECO-083](#eco-083-one-pattern-for-the-files-a-tool-names-for-a-user) | One pattern for the files a tool names for a user | accepted | 2026-11-21 |
| [ECO-084](#eco-084-operational-data-are-kept-as-captures-of-an-unverified-tier-serving-them-is-the-operators-decision) | Operational data are kept as captures of an unverified tier; serving them is the operator's decision | amended by ECO-092, ECO-113, ECO-120 | 2026-11-23 |
| [ECO-085](#eco-085-additions-within-version-1-of-a-released-document) | Additions within version 1 of a released document | amended by ECO-101 | 2026-11-23 |
| [ECO-086](#eco-086-camels-pl-as-a-source-geometry-by-kartograf-the-rest-by-obserwator) | CAMELS-PL as a source: geometry by Kartograf, the rest by Obserwator | amended by ECO-088, ECO-100, ECO-136 | 2026-11-23 |
| [ECO-087](#eco-087-provider-lines-in-one-table-a-gui-declares-a-line-the-kit-does-not-know) | Provider lines in one table; a GUI declares a line the kit does not know | accepted | 2026-11-23 |
| [ECO-088](#eco-088-camels-pls-data-from-imgw-pib-carry-rd-its-licence-is-its-zenodo-records) | CAMELS-PL's data from IMGW-PIB carry RD; its licence is its Zenodo record's | accepted | 2026-11-24 |
| [ECO-089](#eco-089-one-set-of-base-maps-in-the-kit-shared-by-every-gui) | One set of base maps in the kit, shared by every GUI | accepted | 2026-11-24 |
| [ECO-090](#eco-090-one-chart-module-in-the-kit-zoom-pan-and-reset-alike-in-every-gui) | One chart module in the kit: zoom, pan and reset alike in every GUI | amended by ECO-099 | 2026-11-24 |
| [ECO-091](#eco-091-intervals-beside-point-estimates-computed-by-hydrolog-shown-by-obserwator) | Intervals beside point estimates: computed by Hydrolog, shown by Obserwator | accepted | 2026-11-25 |
| [ECO-092](#eco-092-pig-pibs-groundwater-monitoring-as-a-source-cc-by-40-its-terms-linked) | PIG-PIB's groundwater monitoring as a source: CC BY 4.0, its terms linked | amended by ECO-096 | 2026-11-24 |
| [ECO-093](#eco-093-one-command-builder-in-the-kit-generated-from-the-commands-1-entry) | One command builder in the kit, generated from the commands-1 entry | accepted | 2026-11-25 |
| [ECO-094](#eco-094-goniec-a-qgis-plugin-over-the-tools-servers-gpl-20-or-later-the-profile-plugin) | Goniec, a QGIS plugin over the tools' servers: GPL-2.0-or-later, the profile `plugin` | amended by ECO-120 | 2026-11-25 |
| [ECO-095](#eco-095-latarnik-the-access-point-and-gui-hub-every-tools-server-by-one-set-of-rules) | Latarnik, the access point and GUI hub; every tool's server by one set of rules | amended by ECO-120 | 2026-11-25 |
| [ECO-096](#eco-096-the-source-classes-are-state-services-and-other-sources) | The source classes are state services and other sources | accepted | 2026-11-27 |
| [ECO-097](#eco-097-windows-ci-jobs-are-reported-not-blocking-linux-is-the-priority-platform) | Windows CI jobs are reported, not blocking; Linux is the priority platform | accepted | 2026-11-28 |
| [ECO-098](#eco-098-one-protected-pattern-for-the-admin-api-of-every-version) | One protected pattern for the admin API of every version | accepted | 2026-11-28 |
| [ECO-099](#eco-099-the-charts-readout-steps-over-every-series-kit-140) | The chart's readout steps over every series; kit 1.4.0 | accepted | 2026-11-29 |
| [ECO-100](#eco-100-camels-pls-line-is-the-citation-its-authors-ask-for-lk-on-the-strip) | CAMELS-PL's line is the citation its authors ask for; LK on the strip | accepted | 2026-11-30 |
| [ECO-101](#eco-101-english-identifiers-in-addresses-written-names-and-public-names-published-addresses-stay-valid) | English identifiers in addresses, written names and public names; published addresses stay valid | accepted | 2026-12-02 |
| [ECO-102](#eco-102-social-preview-images-from-one-design-a-guis-tags-filled-from-its-own-address) | Social preview images from one design; a GUI's tags filled from its own address | accepted | 2026-12-02 |
| [ECO-103](#eco-103-the-base-map-switcher-in-a-map-control-one-legend-frame-in-the-kit-kit-150) | The base-map switcher in a map control, one legend frame in the kit; kit 1.5.0 | accepted | 2026-12-05 |
| [ECO-104](#eco-104-copernicus-marines-baltic-in-situ-data-as-a-source-line-cm-the-credit-of-24a-records-of-use) | Copernicus Marine's Baltic in situ data as a source: line CM, the credit of 2.4(a), records of use | amended by ECO-112 | 2026-12-06 |
| [ECO-105](#eco-105-the-computation-tools-statystyk-meteorolog-and-oceanolog-beside-hydrolog-hydrogeolog-reserved) | The computation tools: Statystyk, Meteorolog and Oceanolog beside Hydrolog; Hydrogeolog reserved | accepted | 2026-12-06 |
| [ECO-106](#eco-106-szkarpawa-the-framework-of-the-computation-tools-a-run-time-dependency-in-its-own-repository) | Szkarpawa, the framework of the computation tools: a run-time dependency in its own repository | amended by ECO-119 | 2026-12-06 |
| [ECO-107](#eco-107-a-computation-version-per-command-consumers-carry-results-by-it) | A computation version per command; consumers carry results by it | accepted | 2026-12-06 |
| [ECO-108](#eco-108-hydrologs-moved-commands-as-deprecated-aliases-through-014x-a-bounded-exception-to-principle-12) | Hydrolog's moved commands as deprecated aliases through 0.14.x, a bounded exception to principle 12 | accepted | 2026-12-06 |
| [ECO-109](#eco-109-the-national-services-of-sweden-and-finland-and-five-registers-of-state-borders-as-sources) | The national services of Sweden and Finland and five registers of state borders as sources | accepted | 2026-12-08 |
| [ECO-110](#eco-110-koga-a-regional-model-of-the-baltic-sea-is-the-fifteenth-project-registered-before-its-plan-is-approved) | Koga, a regional model of the Baltic Sea, is the fifteenth project, registered before its plan is approved | amended by ECO-111 | 2026-12-09 |
| [ECO-111](#eco-111-hydraulik-holds-the-engines-and-the-boundary-contract-koga-is-the-model-of-a-sea-on-them-with-its-sources) | Hydraulik holds the engines and the boundary contract, Koga is the model of a sea on them, with its sources | accepted | 2026-12-10 |
| [ECO-112](#eco-112-the-lines-of-kogas-model-fields-copernicus-marines-baltic-models-the-climate-data-store-and-e-hype) | The lines of Koga's model fields: Copernicus Marine's Baltic models, the Climate Data Store and E-HYPE | accepted | 2026-12-11 |
| [ECO-113](#eco-113-archiwistas-host-is-the-only-writer-of-the-raw-roots-the-scheduled-downloads-are-its-jobs) | Archiwista's host is the only writer of the raw roots; the scheduled downloads are its jobs | amended by ECO-120 | 2026-12-12 |
| [ECO-114](#eco-114-one-place-for-the-data-one-file-for-its-paths) | One place for the data, one file for its paths | accepted | 2026-12-12 |
| [ECO-115](#eco-115-a-short-readme-for-its-reader-with-absolute-links-docs-is-an-obsidian-vault) | A short README for its reader with absolute links; `docs/` is an Obsidian vault | accepted | 2026-12-13 |
| [ECO-116](#eco-116-neutral-repositories-working-documents-outside-git) | Neutral repositories: working documents outside git | accepted | 2026-12-14 |
| [ECO-117](#eco-117-an-unknown-path-answers-404-an-unknown-admin-path-checks-the-key-first) | An unknown path answers 404; an unknown admin path checks the key first | accepted | 2026-12-14 |
| [ECO-118](#eco-118-one-health-path-for-every-server-never-counted) | One health path for every server, never counted | accepted | 2026-12-15 |
| [ECO-119](#eco-119-one-api-page-of-the-kit-for-every-rest-server) | One API page of the kit for every REST server | accepted | 2026-12-15 |
| [ECO-120](#eco-120-latarnik-the-required-front-of-a-public-deployment-the-tools-serve-computation) | Latarnik, the required front of a public deployment; the tools serve computation | accepted | 2026-12-23 |
| [ECO-121](#eco-121-credentials-in-key-files-at-fixed-paths-never-on-a-command-line-in-a-unit-or-in-a-log) | Credentials in key files at fixed paths, never on a command line, in a unit or in a log | amended by ECO-125 | 2026-12-16 |
| [ECO-122](#eco-122-plan-branches-and-light-checks-per-step-rounds-released-before-nogat-github-releases-by-hand-outside-consumers-and-tag-pins) | Plan branches and light checks per step, rounds released before `nogat`, GitHub Releases by hand, outside consumers and tag pins | accepted | 2026-12-16 |
| [ECO-123](#eco-123-committed-interface-snapshots-and-a-checker-at-candidate-commits) | Committed interface snapshots and a checker at candidate commits | accepted | 2026-12-22 |
| [ECO-124](#eco-124-candidate-api-and-cli-comparison-tables-from-committed-snapshots) | Candidate API and CLI comparison tables from committed snapshots | accepted | 2026-12-22 |
| [ECO-125](#eco-125-deployments-an-account-per-service-encrypted-credentials-registered-ports-one-table-of-addresses) | Deployments: an account per service, encrypted credentials, registered ports, one table of addresses | accepted | 2026-12-23 |
| [ECO-126](#eco-126-public-modules-a-project-names-beside-its-top-level) | Public modules a project names beside its top level | accepted | 2026-12-23 |
| [ECO-127](#eco-127-what-a-web-page-can-make-a-browser-send-a-servers-hosts-writes-and-bodies) | What a web page can make a browser send: a server's hosts, writes and bodies | accepted | 2026-12-23 |
| [ECO-128](#eco-128-how-long-a-server-keeps-a-providers-answer) | How long a server keeps a provider's answer | accepted | 2026-12-23 |
| [ECO-129](#eco-129-one-day-per-project-for-what-its-next-major-removes) | One day per project for what its next major removes | accepted | 2026-12-23 |
| [ECO-130](#eco-130-the-pmaxtp-atlas-one-source-its-edition-named-answers-kept-no-substitute) | The PMAXTP atlas: one source, its edition named, answers kept, no substitute | accepted | 2026-12-23 |
| [ECO-131](#eco-131-a-paused-project-says-so-has-no-routes-and-names-its-last-day-retman) | A paused project says so, has no routes and names its last day: Retman | accepted | 2026-12-24 |
| [ECO-132](#eco-132-one-polish-handbook-of-applied-hydrology-kept-in-hydrolog) | One Polish handbook of applied hydrology, kept in Hydrolog | accepted | 2026-12-24 |
| [ECO-133](#eco-133-one-table-of-units-a-text-a-suffix-a-ucum-code-and-a-cf-name) | One table of units: a text, a suffix, a UCUM code and a CF name | accepted | 2026-12-24 |
| [ECO-134](#eco-134-one-convention-of-the-command-line-for-every-project-that-has-one) | One convention of the command line, for every project that has one | accepted | 2026-12-24 |
| [ECO-136](#eco-136-the-camels-family-one-rule-for-its-data-sets-camels-cz-of-čhmú-under-the-stricter-licence) | The CAMELS family: one rule for its data sets; CAMELS-CZ of ČHMÚ under the stricter licence | accepted | 2026-12-25 |
| [ECO-137](#eco-137-store-prune-is-the-operators-and-stays-out-of-the-catalog) | `store prune` is the operator's and stays out of the catalog | accepted | 2026-12-26 |
| [ECO-138](#eco-138-a-file-as-published-does-not-say-that-its-data-were-processed) | A file as published does not say that its data were processed | accepted | 2026-12-27 |

---

## ECO-001 Nogat is the ecosystem hub

**Amended by ECO-036 (2026-10-20):** third-party tool entries are removed from the registry.

**Decision.** Nogat describes every project of the ecosystem, their
dependencies and shared rules, and is the place from which an agent
coordinates work across repositories. It keeps its original role of
collecting third-party tools for meteorology, hydrology, oceanography and
hydraulics, as registry entries; its own script collection was removed
(ECO-027).

**Why.** The number of projects and cross-project contracts (Kartograf
store read by Archiwista, Hydrolog consumed by Hydrograf and Hydraulik,
Retman adapters over every tool) outgrew per-project documentation.
A cross-project analysis kept in Hydrograf already tried to hold this map
from the point of view of one consumer.

**Rejected.** A dedicated new repository (one more repo to maintain);
keeping the map in Hydrograf (biased to one consumer).

## ECO-002 Machine-readable registry `ecosystem.yaml`

**Amended by ECO-034 (2026-10-20):** the registry records structure, not versions or pins.

**Decision.** The registry of projects is a YAML file in Nogat. Human-readable
overviews are generated from it.

**Why.** Version drift between consumers (Hydrograf pinned Kartograf 0.7.0,
Hydraulik 0.7.2, Retman a commit SHA) is only detectable automatically when
pins are data. YAML is readable by people and agents alike.

**Rejected.** Markdown-only registry (no automatic drift checks).

## ECO-003 Scope: eight projects, BasicHydraulic excluded

**Amended by ECO-094 (2026-11-25):** Goniec, a QGIS plugin, is the ninth
project.

**Amended by ECO-095 (2026-11-25):** Latarnik, the access point of a
deployment and its GUI hub, is the tenth project.

**Amended by ECO-105 (2026-12-06):** Statystyk, Meteorolog and Oceanolog,
computation tools beside Hydrolog, are the eleventh to the thirteenth
projects; the name Hydrogeolog is reserved without a project.

**Amended by ECO-106 (2026-12-06):** Szkarpawa, the framework of the
computation tools, is the fourteenth project.

**Amended by ECO-110 (2026-12-09):** Koga, a regional model of the Baltic
Sea, is the fifteenth project.

**Amended by ECO-120 (2026-12-23):** Tuga, the servers' shared HTTP layer, is
the sixteenth project.

**Decision.** The standard covers Kartograf, Hydrolog, IMGWTools, Hydrograf,
Hydraulik, Retman, Archiwista and Nogat. BasicHydraulic is out of scope at
this stage.

**Why.** Archiwista already depends on Kartograf and IMGWTools stores.
BasicHydraulic has no active development.

## ECO-004 Standard v2.0 is rewritten from practice

**Amended by ECO-056 (2026-11-03):** v1.0 is the shared standards of
2026-01-29 that preceded Nogat, archived in `legacy/shared-2026-01/`; v2.0
is a draft of standard 1.0.

**Decision.** v1.0 (2026-01-29) is archived in `legacy/v1.0/`. v2.0 is
written from what the projects actually do, plus the agent-first
requirements.

**Why.** Six projects forked v1.0 into their own standards (Kartograf v3.5,
Hydrograf v2.1, IMGWTools v1.3, Hydrolog v1.1, Retman v1.0, Archiwista v1.0)
and moved beyond it. v1.0 also contains defects: a non-existent build backend
`setuptools.backends._legacy:_Backend` (absent in setuptools 84.0.0),
contradictory CHANGELOG locations, `fail_under = 60` versus the 80% rule,
`mypy src/` with a mandatory flat layout, an agent-in-Docker workflow nobody
uses, a PR review process that does not match single-author work, and links
to a `shared/standards/` path that does not exist in the workspace.

## ECO-005 English everywhere, Polish only in the end-user interface

**Decision.** Code, identifiers, docstrings, comments, all documentation
(README, CLAUDE.md, AGENTS.md, llms.txt, PRD, SCOPE, ARCHITECTURE, ADRs,
PROGRESS, CHANGELOG, research notes, specs), MCP and catalog descriptions,
error codes and machine fields are in English. There is no Polish README.
Polish remains only in the end-user interface of applications (web UI of
Hydrograf and Archiwista, Retman conversation, human-readable CLI messages),
because target user groups are in Poland. English user-interface text is
available as an option wherever a language switch exists.

**Why.**
- AI agents search, rank and parse documentation in English. Indexers
  exclude non-English content by default (Context7 skips `i18n/pl*`).
- Multilingual tool-calling research shows models pick the right tool in any
  language but generate parameter values worse outside English
  (https://arxiv.org/abs/2601.05366).
- One language removes duplicated maintenance (no README.pl.md).
- The audience of the applications is Polish, so their interface stays
  Polish.

**Rejected.** Polish internal documentation with an English README (two
languages to maintain, internal docs invisible to agents); bilingual README.

**Consequence.** Existing Polish documentation is translated during adoption.

## ECO-006 Single author identity, no AI attribution

**Amended by ECO-038 (2026-10-20):** the author identity is checked, not the committer;
merge commits created by GitHub are exempt.

**Decision.** Every commit has author and committer `Daldek <git@debever.pl>`.
Commit messages contain no `Co-Authored-By` trailers for AI tools and no
"Generated with ..." lines. Applies to commits made by agents.

**Why.** Kartograf adopted this on 2026-10-09; Retman and
Archiwista already follow it. Hydrolog, IMGWTools, Hydrograf and Hydraulik
still record `Claude <agent@local>` as author and AI trailers. Five email
variants of the same person fragment `git shortlog` and GitHub contribution
data.

## ECO-007 One-off history rewrite

**Decision.** History of Kartograf, Hydrolog, IMGWTools, Hydrograf and
Hydraulik is rewritten once: author/committer `Claude <agent@local>` and
every Daldek email variant become `Daldek <git@debever.pl>`, AI
`Co-authored-by` trailers and "Generated with Claude Code" lines are removed.
The third-party contributor in IMGWTools keeps their identity.

**Why.** ECO-006 applied to history. A dry run on mirror copies
(2026-10-19, `git-filter-repo` a40bce548d2c) removed all AI trailers and
`agent@local` identities with unchanged commit counts and identical trees
for every branch and tag.

**Consequences.** All commit hashes change; force-push of branches and tags;
SHA pins and SHA references in documentation must be remapped; GitHub keeps
old commits reachable through IMGWTools pull request #1; five
GitHub-signed commits lose their signature. Procedure: `ADOPTION_PLAN.md`.

## ECO-008 `main` and `develop` in every repository

**Decision.** `main` (released state, default branch on GitHub) and `develop`
(integration) in every repository. IMGWTools renames `master`/`slave`;
Nogat gains `develop`; Hydraulik makes `main` its default branch.

**Why.** Six of eight repositories already use it. One convention lets an
orchestrating agent operate without per-repo branch tables. Links in
generated `llms.txt` point at branch names, and IMGWTools currently links to
`master`.

## ECO-009 Ruff for formatting and linting

**Decision.** `ruff format` and `ruff check` everywhere. Hydrolog moves from
Black and flake8.

**Why.** Seven of eight Python projects use ruff. `ruff format` is
Black-compatible, so the code diff is small. One tool replaces formatter,
linter, isort and pydocstyle.

## ECO-010 mypy as the only type checker

**Amended by ECO-033 (2026-10-20):** there is no shrinking baseline; mypy shortfalls use
per-module overrides listed as deviations.

**Decision.** mypy everywhere; IMGWTools moves from pyright; Hydraulik adds
it. New code targets `strict`; existing projects may keep a recorded
baseline that only shrinks.

**Why.** Five projects already use mypy. One checker means one
configuration vocabulary and one baseline mechanism for agents. Strictness
today ranges from `strict = true` (Archiwista) to a baseline without strict
(Kartograf); a ratchet allows convergence without blocking work.

## ECO-011 `src` layout

**Amended by ECO-036 (2026-10-20):** Nogat uses `src/nogat/` once it ships the `nogat`
package; Hydrograf `backend/` stays exempt.

**Amended by ECO-094 (2026-11-25):** a QGIS plugin keeps its code in its
folder at the root, `<folder>/`, which QGIS loads (DEV-5.1).

**Decision.** Every distributable Python package uses `src/<package>/`.
Kartograf, Hydrolog, Retman and Archiwista migrate. Exempt: Hydrograf
`backend/` (deployed application, not a distributed package) and Nogat.

**Why.**
- Recommended by PyPA
  (https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/):
  tests run against the installed package, not the working directory.
- The projects are installed by each other from git and later from PyPI, and
  they ship non-Python data that a flat layout silently hides when missing
  from the wheel: Hydrolog agent-guide templates (`.md`), Retman `.toml` and
  `.jsonl`, Archiwista web assets (`.css`, `.js`, `.pbf`).
- Agents often check `python -c "import pkg"` from the repository root. In a
  flat layout that succeeds even when the environment is broken; in `src`
  layout it fails loudly.
- `src/` marks unambiguously where the code is.

**Cost.** `git mv` and path updates in pyproject, ruff, coverage, mypy and
documentation. Import paths do not change.

## ECO-012 uv and lock files

**Amended by ECO-037 (2026-10-20):** installs use `uv sync --locked` everywhere.

**Decision.** uv is the package and environment manager. Libraries declare
version ranges in `pyproject.toml` and commit `uv.lock` for reproducible
development. Applications commit `uv.lock` and deploy from it
(`uv sync --frozen`).

**Why.** A lock file records exact versions and hashes of every direct and
transitive dependency. Hydrograf broke twice on unlocked rebuilds
(`sqlalchemy` 2.1 switching driver, `affine` 3.x breaking numba). Libraries
must not force exact versions on consumers, so they publish ranges. uv
produces a cross-platform lock, manages the Python version and is already
used by Retman. Archiwista's `requirements.lock` with hashes is replaced by
`uv.lock`.

## ECO-013 PROGRESS holds current state, history is archived

**Amended by ECO-039 (2026-10-20):** history is git log and CHANGELOG; there is no monthly
archive.

**Amended by ECO-116 (2026-12-14):** the progress note, formerly
`docs/PROGRESS.md`, is a working document kept outside git.

**Decision.** `docs/PROGRESS.md` holds current status, the last session and
next steps (target 300 lines or less). Older sessions move to
`docs/progress/YYYY-MM.md`.

**Why.** Append-only PROGRESS files reached 3,637 lines (Kartograf) and
145 KB (Hydrograf). Agents read PROGRESS at every session start, so its size
is paid every time and older entries crowd out current state. History stays
available by month.

## ECO-014 CLAUDE.md for developers, AGENTS.md for users

**Decision.** `CLAUDE.md` instructs agents that develop the repository.
`AGENTS.md` and `llms.txt` instruct agents that use the tool, are generated
from the command catalog and are never edited by hand.

**Why.** Kartograf forbade AGENTS.md while Hydrolog and IMGWTools generate it.
The two audiences need different content. Claude Code reads AGENTS.md only
when CLAUDE.md is absent, while Codex, Cursor, Copilot and others read
AGENTS.md (https://agents.md/), so AGENTS.md must end with a pointer to
CLAUDE.md for agents that develop the repository.

## ECO-015 Shared error registry

**Decision.** One registry of error codes, exit codes and HTTP statuses for
every project: `error_registry.json` with `ERROR_REGISTRY.md`.

**Why.** Kartograf, Hydrolog and IMGWTools each built a registry with the same
idea and conflicting numbers: exit 4 means `conflict` in IMGWTools and
`calculation_error` in Hydrolog; exit 8 means `store_unavailable` and
`forbidden`; exit 1 mixes domain failures with internal errors in Kartograf.
Agents and Retman that chain tools cannot interpret an exit code without
knowing which tool emitted it.

## ECO-016 Ecosystem dependencies pinned to released versions

**Amended by ECO-034 (2026-10-20):** pins are read from the repositories, not recorded in
`ecosystem.yaml`.

**Decision.** A project depends on another ecosystem project only through a
released version: a tag now, a PyPI version once published. Commit-SHA pins
and editable sibling installs are temporary and recorded in `ecosystem.yaml`.

**Why.** Tags (Hydrograf, Hydraulik) survived the 2026-10-08 Hydrograf history
rewrite; SHA pins (Retman) and branch-based editable installs (Archiwista)
break on every rewrite or rebase and hide which release a consumer supports.

## ECO-017 Agent-first design

**Decision.** Projects are designed so that AI agents discover, understand and
prefer the tools when they fit the task. README, library, CLI, MCP, REST,
`llms.txt` and `AGENTS.md` follow `AGENT_INTERFACE.md` and
`DOCUMENTATION_STANDARDS.md`.

**Why.** Agents are the primary operators of these tools. Agents choose tools
by precise scope, names, descriptions, schemas and recoverable errors. They
penalise slogans: MCP guidance discourages "best server" claims in
instructions, and Context7 rejects promotional descriptions. Measured
evidence:
- Context files on average do not raise success and cost more than 20% extra
  (https://arxiv.org/abs/2602.11988).
- A docs index in AGENTS.md beat skills on APIs outside training data
  (https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals).

Niche tools such as these benefit, but only from lean, precise context.

## ECO-018 MCP tool names carry a project prefix

**Decision.** Every MCP tool name starts with the project prefix
(`kartograf_`, `imgw_`, `hydrolog_`, ...).

**Why.** Retman and agents load several servers at once. Generic names such
as `get_catalog` or `store_entries` collide, and `serverInfo.name` is not
guaranteed unique. Namespacing improves tool selection
(https://www.anthropic.com/engineering/writing-tools-for-agents).

## ECO-019 CLI errors go to the last line of stderr

**Decision.** On failure the CLI writes the error document as the last line of
stderr. stdout carries only the result document.

**Why.** IMGWTools already does this; the CLI specification for agents
recommends it (https://clispec.dev/); stdout then always parses as the result
type. Kartograf currently emits `kartograf-error/1` on stdout and changes.

## ECO-020 Breaking changes are acceptable during adoption

**Decision.** Adopting v2.0 may break public interfaces (error codes, envelope
fields, MCP tool names, CLI channels). Breaking changes are recorded in
CHANGELOG with migration notes; no compatibility shims.

**Why.** All projects are pre-1.0 or in early major versions and the known
consumers are in this ecosystem. Converging now costs less than carrying
aliases.

## ECO-021 Publish to PyPI, then conda-forge

**Amended by ECO-035 (2026-10-20):** conda-forge and other channels are deferred until a
user asks.

**Decision.** Every distributable package is published to PyPI. conda-forge
follows for packages with a geospatial native stack. Further channels are
listed in `RELEASE_AND_DISTRIBUTION.md`.

**Why.** PyPI enables one-line installs (`uvx`, `pip`) and is required for the
official MCP Registry, which hosts metadata only and points at a public
package (https://modelcontextprotocol.io/registry/about). conda-forge
resolves GDAL/PROJ/rasterio binaries that pip users struggle with on Windows,
which matters for Kartograf, Hydraulik and Hydrograf users.

## ECO-022 Common distribution name pattern

**Status: accepted 2026-10-20.** Option A (`nogat-`). The user package
itself is `nogat` (ECO-026).

One prefix or suffix is shared by all distributed packages, instead of a
one-off fix for Kartograf.

**Facts (checked 2026-10-19).**
- `kartograf` is taken on PyPI (1.0.2) and conda-forge (2.0.0) by
  OpenFreeEnergy, a package for mapping atoms between molecules
  (https://github.com/OpenFreeEnergy/kartograf). It installs the import
  package `kartograf`.
- `imgwtools` on PyPI (2.1.1) belongs to this ecosystem.
- All seven names are free on PyPI and conda-forge under each candidate
  pattern: `nogat-<name>`, `daldek-<name>`, `<name>-pl`, `py<name>`.

**What the pattern applies to.** Distribution names on PyPI and conda-forge
only. Repository names, CLI commands (`kartograf`, `imgw`, `hydrolog`), MCP
server and tool names and import names stay as they are, unless option E is
chosen.

**Options.**

| | Pattern | Example | For | Against |
|---|---|---|---|---|
| A | brand prefix `nogat-` | `nogat-kartograf`, `nogat-hydrolog`, `nogat-imgwtools` | Names the ecosystem; PyPI search "nogat" lists the whole family; matches the hub | `imgwtools` moves to a new name; the name of the hub repository becomes the brand |
| B | country suffix `-pl` | `kartograf-pl` | Signals the Polish focus | Misleading: Kartograf and IMGWTools already cover Czechia, Slovakia is planned |
| C | author prefix `daldek-` | `daldek-kartograf` | Clear ownership | Personal handle, not a family name; says nothing about the domain |
| D | `py` prefix | `pykartograf` | Common Python habit | Generic; does not group the family |
| E | A plus namespace package | `nogat-kartograf`, `import nogat.kartograf` | Removes the import clash with OpenFreeEnergy `kartograf` | Every import in every consumer changes; longer imports in agent-written code |

**Recommendation.** A. The import clash with OpenFreeEnergy `kartograf`
requires both packages in one environment, which is unlikely across chemistry
and GIS; the README "When not to use" section names the other package to
prevent agent confusion. The published `imgwtools` gets a final release whose
README points to `nogat-imgwtools`; no code shim (ECO-020).

## ECO-023 Commit messages in English

**Decision.** Commit messages are in English, including the description.

**Why.** ECO-005: only the end-user interface stays Polish. Commit history is
internal documentation that agents read (`git log` at session start,
CHANGELOG preparation).

**Rejected.** Polish descriptions with English type and scope (current
practice in Kartograf, Retman and Archiwista).

**Consequence.** Existing commit messages are not translated; the history
rewrite (ECO-007) changes only identities and AI attribution.

## ECO-024 Registry records exchanged data

**Amended by ECO-034 (2026-10-20):** structure only; no versions, pins or release sets.

**Decision.** `ecosystem.yaml` records, besides dependencies, what each
project provides (`provides`), how a consumer reaches it (`via`) and which
provided ids cross each dependency (`exchange`), planned dependencies
(`status: planned`) and external data sources (HUB-2.5 to HUB-2.7).
`docs/ECOSYSTEM_MAP.md` is generated from it (HUB-4.5).

**Why.** The ecosystem needs a map of which information the tools exchange
and how they depend on each other. Format stability is the real contract:
Archiwista reads Kartograf sidecars and manifests, Retman reads both tools'
catalogs and envelopes, Hydrolog reads files exported by IMGWTools and
Kartograf without importing them. A dependency list without formats hides
these consumers.

**Rejected.** A hand-written Markdown map (ECO-002: drifts from the registry);
a separate contracts file (two sources for one graph).

## ECO-025 Coordinated releases form a verified release set

**Amended by ECO-035 (2026-10-20):** the set is verified on Python 3.12 and on the
newest stable Python that CI runs (REL-7.1), not on one version.

**Amended by ECO-037 (2026-10-20):** the published set is the `nogat` repository at its
tag; candidates are verified by a Nogat CI workflow.

**Decision.** The coordinated releases of the ecosystem tools are pinned in
Nogat as a release set: every project at a tag and every third-party package
at one version, for one Python version, verified by running each project's
tests in that environment (REL §6). Projects lock against the set's
constraints.

**Why.** Coordinated releases need to be kept as a tested
configuration with the same external package versions everywhere. On
2026-10-20 the declared ranges did not conflict (`scripts/ecosystem.py deps`),
but the environments did: 59 packages at different versions, Python 3.12 and
3.13 mixed, and only Retman and Archiwista had lock files. Divergence comes
from resolving each project at a different time, so ranges alone do not
prevent it; a shared lock does.

**Rejected.** Exact pins in every `pyproject.toml` (breaks library users and
REL-5.2); one shared environment for development only (does not give a
released, verified configuration); harmonising lower bounds without a lock
(still resolves to different versions over time).

## ECO-026 Nogat is the users' installable environment

**Amended by ECO-037 (2026-10-20):** until every member is on PyPI, `nogat` is installed
from its git tag; uv is the only documented installer.

**Decision.** Besides maintaining the ecosystem (standards, registry, map of
dependencies), Nogat is a package. `uv tool install nogat` installs every
tool and all their Python dependencies, at the versions of one verified
release set, as one uniform working environment. Each Nogat release is a
release set; Nogat versions follow SemVer. Docker, SFINCS, PostGIS and similar
system components are not installed but checked (HUB §7).

**Why.** Nogat is meant to be the single working environment for
users, with all dependencies handled by one command. Installing the tools
separately leads to the version spread measured on 2026-10-20 (ECO-025).

**Rejected.** Nogat as a maintenance tool only (users would assemble the
environment themselves); CalVer named after the month of a set (SemVer
also tells users whether an upgrade may break their scripts).

**Consequence.** The package pins exact versions, so it is installed in its
own environment.

## ECO-027 Nogat drops its legacy script collection

**Decision.** The R plotting script and its renv environment, the RStudio
project, the Copernicus Marine download scripts, the sample NetCDF and CSV
files and the old `requirements.txt` are removed from Nogat. Third-party
tools stayed as registry entries until ECO-036 removed them.

**Why.** None of the R code, data files and other legacy content met the
tool standard (R cannot ship in the Python package, the scripts had no
catalog or `--json`, sample data does not belong in a package), and
nothing in the ecosystem used it.

**Rejected.** Turning the Copernicus scripts into `nogat marine` commands;
keeping them as an unpackaged collection.

**Consequence.** The files remain in git history before 2026-10-20.

## ECO-028 One user environment for all tools

**Amended by ECO-033 (2026-10-20):** credentials come from environment variables only; there
is no keyring.

**Amended by ECO-121 (2026-12-16):** a credential comes from its key file in
`<config>/nogat/keys/` or the file named by `<NAME>_FILE`, and from an
environment variable only for a person's one-off command.

**Decision.** All tools read shared settings from `nogat.toml` and `NOGAT_*`
variables, keep stores under one data directory and caches under one cache
directory, name their own variables `<TOOL>_<KEY>`, take credentials only
from the environment or the system keyring, and document how to back up
their stores (DEV §18). Each tool still works alone.

**Why.** The `nogat` package (ECO-026) is meant to be one working
environment. On 2026-10-20 each tool configured itself differently: Kartograf
wrote its cache into the current directory, IMGWTools used about twenty
`IMGW_*` variables, Retman its own `retman.toml`, Archiwista platform
directories, and the language was set per tool (`IMGW_LANG`,
`HYDROLOG_LANG`). `nogat init` could not configure that in one step.

**Rejected.** A shared configuration library imported by every tool (a new
dependency between all projects for reading one TOML file); configuration
only in `nogat` passed to tools on the command line (tools used alone would
lose it).

## ECO-029 Automated dependency updates and audit

**Amended by ECO-040 (2026-10-20):** Dependabot covers GitHub Actions only; the audit is
informative.

**Decision.** Dependabot for GitHub Actions and `uv.lock`, actions pinned by
commit SHA, a blocking `pip-audit` job, third-party updates per release set
and patch releases for vulnerabilities between sets (DEV-13.6, DEV-13.7).

**Why.** Nothing was automated on 2026-10-20; Hydrograf's audit did not
block. Release sets fix versions for months, so known vulnerabilities need a
path that does not wait for the next set. Tags of actions can be moved by
their owners; a SHA cannot.

**Rejected.** Renovate (one more service; Dependabot is built into GitHub and
supports uv); updating third-party packages in each project independently
(undoes ECO-025).

## ECO-030 Protected branches require green CI only

**Amended by ECO-037 (2026-10-20):** merge commits only, no bypass actors, release tags
protected.

**Decision.** `main` and `develop` accept changes only through pull requests
with green required CI checks; no review is required while the author is the
only maintainer (DEV-3.6).

**Why.** The repositories have one developer, so green CI is the only
condition. Agents then cannot push unchecked code to shared branches even
if they ignore DEV-3.3.

**Rejected.** Required reviews (no second maintainer); no protection
(DEV-3.3 enforced by agent discipline only).

## ECO-031 External contributors keep their identity

**Amended by ECO-038 (2026-10-20):** messages are checked when commits enter `develop`.

**Decision.** DEV-4.2 (single author identity) applies to the author's and
agents' commits. Commits from external contributors keep their identity; the
gate skips the author check for pull requests from forks, and the CLA is
signed in the pull request and recorded in `CONTRIBUTORS.md` (DEV-16.4,
DEV-16.5).

**Why.** The gate template rejected every author other than
`git@debever.pl`, which would have blocked every outside pull request; the
CLA needs the contributor's identity to mean anything. The history rewrite
already keeps the third-party author `PL1B5J` (ADOPTION_PLAN phase 1).

## ECO-032 Small, explicit support policy

**Superseded by ECO-035.**

**Decision.** Tier-1 platforms are the three CI systems; Python versions are
dropped only in a major `nogat` release and not before upstream end of life;
fixes go to the latest release, security fixes to the previous major for 6
months (REL §7).

**Why.** Users of `nogat` need to know whether they can stay on an older
release and whether their platform is tested; one maintainer can only
support a narrow window.

## ECO-033 Zen of Nogat and one way to write a rule

**Amended by ECO-046 (2026-10-21):** the version moves when the standard is
published to `main`, not at every change.

**Decision.** The standard starts from twelve principles (standards/README.md,
"Zen of Nogat"). Every requirement is mandatory; `MAY` marks an option; there
is no SHOULD. A requirement is one or two sentences with an optional one-line
*Why*; dated facts and the state of named projects stay out of rules. Every
change of the standard bumps its minor version.

**Why.** One maintainer develops the ecosystem with agents. The 2.0 text had
279 items and about 18,000 words; 148 of 227 requirements carried no keyword,
so nobody could tell a rule from a description, and five same-day amendments
all stayed "2.0".

**Rejected.** Keeping RFC 2119 with three strengths (agents cannot apply
SHOULD without a criterion).

**Consequence.** Rules that could not be checked were removed or reduced to
what a check can enforce: the shrinking mypy baseline (ECO-010) and the
keyring for credentials (ECO-028).

## ECO-034 The registry holds structure only

**Decision.** `ecosystem.yaml` records what only Nogat knows: projects, their
roles, what they provide, who depends on whom, through what and with which
formats. Versions, pins and release tags are read from the repositories by
`nogat ecosystem drift` (`uv run scripts/ecosystem.py drift` until the
package exists).

**Why.** Copies of versions and pins had to be edited by hand at every
release and pin change; the drift check compared one copy with another, not
with the repositories (Zen 2).

**Rejected.** Hand-kept versions and pins (simpler script, stale data).

## ECO-035 Minimal support and three channels

**Amended by ECO-097 (2026-11-28):** Linux and macOS are supported; Windows
is supported as best effort, verified and reported on its CI runner, and its
failure blocks no merge, release or release set.

**Decision.** Supported is the latest release set and the latest release of
each member, on the three CI runners, on the Python versions the set
verified. Distribution channels are PyPI, GitHub Releases and the MCP
Registry; others wait until a user asks.

**Why.** One maintainer cannot keep backports, untested platform tiers or
six further channels.

**Rejected.** Tier-2 platforms, six-month backports, EOL promises (ECO-032).

## ECO-036 Three profiles: tool, app, hub

**Decision.** Profiles are `tool` (installable Python package), `app`
(deployed service) and `hub` (Nogat). `library`, `pipeline` and `assistant`
become `tool`; `external` is removed with third-party registry entries.

**Why.** Six profiles for eight projects, three of them with one project
each, multiplied applicability rules without changing what the projects do.

## ECO-037 One release path

**Decision.** A release is: verified code, a release pull request into
`develop` that changes only version, CHANGELOG, lock and member pins, a pull
request `develop` → `main` merged with a merge commit, and a tag on that
commit. Hotfixes branch from `main` and return to `develop`. A release set
candidate is verified by a Nogat CI workflow on the three runners; the
published set is the `nogat` repository at its tag, installed from git until
the members are on PyPI. Rulesets allow merge commits only, have no bypass
actors and protect `v*` tags.

**Why.** The 2.0 text tagged "exactly the verified commit", which a
pull-request merge cannot produce; it published `nogat` to PyPI before its
members could be there (PyPI rejects git dependencies); and it relied on
manual verification on three machines.

**Rejected.** Trunk-based development without `develop` (`develop` stays,
ECO-008); squash merges (would make `develop` and `main` diverge).

## ECO-038 Commits are checked once, on entry to develop

**Amended by ECO-049 (2026-10-21):** messages are checked on every pull
request into `develop` (the author only on the repository's own branches),
and hotfix commits on their pull request into `main`.

**Decision.** The gate and CI check commit messages and the author when
commits enter `develop` (locally and on pull requests into `develop` from the
repository's own branches); pull requests into `main` and pushes are not
re-checked. The committer is not checked.

**Why.** Re-checking the whole unreleased history in the release pull request
failed on any Dependabot, contributor or GitHub-made commit; GitHub sets
itself as committer of merge commits.

## ECO-039 One planning document, one request list, short PROGRESS

**Amended by ECO-043 (2026-10-21):** needs for another project are GitHub
issues labelled `request` in that project's repository.

**Amended by ECO-116 (2026-12-14):** the plans and the progress note are
working documents kept outside git; no repository holds `docs/plans/` or
`docs/PROGRESS.md`.

**Decision.** Plans, specifications and research notes for new work are one
kind, `docs/plans/YYYY-MM-DD-slug.md`. Needs for another project are entries
in Nogat `docs/requests/<Project>.md`, read at that project's session start.
PROGRESS holds status, next steps and open questions only.

**Why.** Seven places held "think before coding" and two destinations held
cross-project needs; PROGRESS duplicated git history.

## ECO-040 Dependabot for actions, audit informs

**Decision.** Dependabot updates GitHub Actions; Python vulnerabilities come
from GitHub's Dependabot security updates and a non-required `pip-audit` job
over PyPI packages. Third-party versions change with release sets.

**Why.** Weekly `uv.lock` pull requests contradicted release sets (ECO-025),
and a required audit could never pass in projects that depend on siblings
through git (no hashes).

## ECO-041 Hydraulik stays MIT; SFINCS is not distributed

**Amended by ECO-115 (2026-12-13):** Hydraulik's USAGE, not its README,
names them with `CLAUDE.md` (DEV-13.5).

**Decision.** The Hydraulik repository stays MIT. The SFINCS engine is not
distributed with it: users run it themselves, for example from a Docker image.

**Why.** SFINCS runs as an external engine, so Hydraulik does not
distribute it.

**Consequence.** The `README.md` and `CLAUDE.md` of Hydraulik name
`hydromt_sfincs` (GPL-3.0) and SFINCS as external, per DEV-13.5.

## ECO-042 Agent-facing text follows the channel

**Decision.** Machine output is English whatever the user's language:
`--json` output, the error document on the last stderr line, MCP results and
descriptions, REST responses unless the client sends `Accept-Language`
(browsers of a web UI do). `lang` (default `pl`) selects the language of
human-readable output only. `hint` is in the language of `message`.

**Why.** With `lang = pl` as the default, the error document that agents
parse carried Polish `title` and `message`, against Zen 9 and AGI-9.2's own
reason ("agents work best in English"); an agent's result also depended on
the user's setting.

**Rejected.** English by default everywhere (end users would have to
configure Polish); Polish by default in machine output (agents get Polish).

## ECO-043 Needs between projects are GitHub issues

**Decision.** A need in another project is a GitHub issue labelled `request`
in that project's repository; the session that resolves it closes it.
Nogat `docs/requests/` and the hub requirement that kept it are removed.

**Why.** DEV-17.5 allowed an agent to change only its session's repository,
yet asked it to write and delete entries in Nogat; every request cost a Nogat
branch, gate and pull request. Issues need no commit and are read where the
work happens.

**Rejected.** An exception for Nogat request files (a pull request per
request); needs in the requesting project's PROGRESS (scattered list).

## ECO-044 Nogat's tooling reports errors by the registry

**Decision.** Nogat's scripts report failures with registry codes and exit
codes, and print the `nogat-error/1` document as the last stderr line: a
malformed input is `data_error`, a missing one `not_found`, a stale
generated file or incompatible ranges `conflict`, a wrong call
`validation_error`, a defect `internal_error` (HUB-4.8). The rest of the
command shape (`--json` envelopes) waits for the `nogat` package.

**Why.** The scripts exited 1 for failed checks, which ERR §2 reserves for
`internal_error`; agents could not tell a stale map from a crash.

**Rejected.** Exempting the hub from ERR until the package exists (two
meanings of exit 1 in one ecosystem).

## ECO-045 Precedence of conflicting requirements

**Decision.** When two requirements conflict, safety and the author's
approvals (DEV-3.3, DEV §13) come first, then the requirement that names a
profile or is narrower, then the general one. The agent follows the higher
one and reports the conflict as an issue in Nogat labelled `standard`.

**Why.** Every requirement is mandatory (ECO-033), so a conflict left an
agent with no rule to follow; reporting it turns the conflict into a fix of
the standard.

**Rejected.** Stopping and asking the author at every conflict (blocks
autonomous work on known conflicts).

## ECO-046 The standard is tagged when published

**Amended by ECO-056 (2026-11-03):** a version exists from its tag on
`main`; the version `develop` carries may be renumbered until then.

**Decision.** Changes of the standard accumulate on `develop` under the next
version and its changelog; the merge into `main` is tagged `std-X.Y`, and
the next change starts X.(Y+1).

**Why.** ECO-033 bumped and tagged at every change. The standard changed many
times before it reached `main`; a tag per change would have produced
versions no project could use, and ERR-3 needs a tag only for what projects
copy.

**Rejected.** A minor version and tag per change (ECO-033).

## ECO-047 Plan approval is a line in the plan

**Decision.** After the author approves a plan in a session, the plan gets
`Approved: YYYY-MM-DD` under its title; code starts only after that line
exists (DEV-17.4).

**Why.** DEV-17.4 required approval before code but left no record, so an
agent in a later session could not tell an approved plan from a draft.

**Rejected.** A merged pull request per plan (a review cycle before every
interface change).

## ECO-048 Nogat's AGENTS.md routes and links

**Decision.** Nogat's AGENTS.md is generated from the registry: a routing
table (task → tool → entry command) with links to each tool's AGENTS.md. The
tools' blocks are not inlined; the AGENTS.md budget of DOC-1.7 applies.

**Why.** Seven blocks of up to 60 lines and a routing table exceed the
200-line budget, and clients truncate AGENTS.md (Codex reads 32 KiB).

**Rejected.** A separate, larger budget for the hub (more context for every
agent starting in Nogat).

## ECO-049 Hotfix commits are checked on entry to main

**Decision.** Commit messages are checked on every pull request into
`develop`, the author only on pull requests from the repository's own
branches (DEV-4.5). Pull requests from `hotfix/*` into `main` get the same
checks, because their commits enter `main` before `develop`.

**Why.** ECO-038 checked commits on entry to `develop`, which hotfix commits
reach only after they are released; its text also limited message checks to
the repository's own branches, which DEV-4.5 and the CI template did not.

**Rejected.** Checking every pull request into `main` (re-checks released
history, the failure ECO-038 removed).

## ECO-050 Agent documents have canonical schemas in Nogat

**Decision.** The result envelope, the error document and the command
catalog have JSON Schemas in Nogat `schemas/agent/` (`result-1`, `error-1`,
`commands-1`); the error schema is generated from `error_registry.json`.
Projects copy them with the registry (ERR-3) and validate their documents in
contract tests. The contract they encode: an error prints nothing on stdout
and the error document on stderr; `partial` and `failed` print the envelope
and no error document; a failed unit carries a registry `code`;
`validate_command` checks options without planning; the MCP catalog tools are
`<tool>_commands_list` and `<tool>_commands_schema`; a catalog command lists
its MCP `families`.

**Amended by ECO-058 (2026-11-12):** the envelope `nogat-handoff/1` that
GUIs exchange is a canonical schema too, in `schemas/exchange/`, copied and
checked the same way; `drift` reports every copy (DEV-15.6).

**Amended by ECO-075 (2026-11-15):** the summary of the catalog,
`<tool>-command-list/1`, has its own schema `command-list-1`.

**Amended by ECO-106 (2026-12-06):** a tool on Szkarpawa takes the schemas
and the registry through Szkarpawa's copies (DEV-15.6).

**Why.** AGENT_INTERFACE.md defined the documents in prose only, without
examples; seven projects could each claim AGI-1.2 and still emit different
documents. The review also found the stream contract on errors, the meaning
of `validate_command`, the `core` family field and the catalog tool name
(which broke AGI-5.2's pattern) undefined.

**Rejected.** Each project writing its own schemas (drift, Zen 2); a Python
package of validators before the `nogat` package exists (one more
distribution to release).

## ECO-051 One data-output convention

**Decision.** A tool with a versioned store writes data in the same two modes
everywhere (DEV §19): plain files in a directory (`--output-dir`, `-o`) with
no metadata, or the store (`--root`) with sidecars and a marker file; an
export writes one file (`--output`). With neither option a command writes to
the store at `<data_dir>/<tool>`. A plain write checks every target before
the first byte, goes through a staging directory and replaces an existing
file only with `--force`. A store is recognised by its marker file name, so
no tool imports another to refuse a nested store. A writing command lists
`files[]` with path, size, SHA-256 and status.

**Why.** On 2026-10-24 the two store tools disagreed: Kartograf's `-o` was a
store root and no command wrote a plain file; IMGWTools had `--root`, the
variable `IMGW_STORE_ROOT`, `--path` for exports and a plain download into
`data/downloaded` of the current directory. The same call meant different
things in two tools (AGI-1.2, Zen 1), and a rule written for one tool would
have been written again for the second (Zen 11). Both tools are untagged, so
the change lands before their first release and needs no data migration
(ECO-020).

**Rejected.** The variant drafted on the Kartograf branch
`claude/vigilant-faraday-finqvd` (its ADR-048): `--output` for the plain
directory and `--store` for the store (AGI-3.4 gives `--output` to a file and
`--root` to the store root); one of the two required, neither an error (the
store already has a place, DEV-18.2); no flag to overwrite (a second download
needs a manual delete, while AGI-3.4 already gives `--force` the meaning
"ignore existing results"); Kartograf alone, with HSG outside plain mode
(IMGWTools would keep its own names). A shared store library imported by all
tools (a new dependency between all projects, against Zen 10; the layouts
differ per tool, and a marker file name needs no import).

**Consequence.** Kartograf and IMGWTools adopt DEV §19 before their first
release; their consumers change the calls that gave a store as `output_dir`
or `-o`.

## ECO-052 The routing table is registry data

**Amended by ECO-094 (2026-11-25):** a plugin, like the hub, has no routes:
it has no CLI or REST interface (HUB-2.9).

**Amended by ECO-106 (2026-12-06):** a library, a tool with no CLI, MCP or
REST interface of its own, has no routes either (HUB-2.9).

**Amended by ECO-115 (2026-12-13):** an `app` links its USAGE, where README's
material for agents moved (HUB-4.3).

**Amended by ECO-131 (2026-12-24):** a paused project has no routes (HUB-2.1).

**Decision.** The rows of Nogat's AGENTS.md routing table (ECO-048) are the
`routes` of `ecosystem.yaml`: for each project a `task` and the `command` that
starts it (HUB-2.9). `uv run scripts/ecosystem.py agents` writes the file,
`agents --check` is a step of the gate, and a contract test compares the file
with the generator (HUB-4.3, DEV-10.4). Each row links the tool's guide as raw
Markdown on `main`; an `app`, which has no AGENTS.md, links its README.

**Why.** Which tool covers a task is the one thing only Nogat knows, so it
belongs in the registry (ECO-034). The tools' catalogs cannot supply it: Nogat
imports no tool (HUB-1.2), the gate runs offline without the checkouts, and a
catalog lists every command (Kartograf alone has more than forty), not the
tasks a person states. Raw Markdown is what an agent fetches without HTML
(DOC-5.2), and every repository releases from `main` (DEV-3.1).

**Rejected.** Reading each tool's `commands list` when generating: it needs
every tool installed, the file would change with each tool's release, and the
gate could not run offline. A row for every command of every tool: the tools'
own guides list them, and the file would exceed its budget (ECO-048).

**Consequence.** `validate` checks that a route starts with its project's CLI,
not that the tool still has the command; when a tool renames or drops an entry
command, its route changes in the registry in the same plan (HUB-5.2).

## ECO-053 Development versions of a pinned producer, and tests in a wheel

**Decision.** The integration dry run of 2026-10-25 ended in three decisions.
(1) While a consumer pins a producer by commit (REL-5.3), the range of
producer versions it declares as supported starts at the producer's
development version of the pending release: `>=0.8.0.dev0,<0.9`; its release
pull request narrows it to `>=0.8.0` with the tag. Runtime checks use the same
range, with `prereleases=True` (REL-5.6). (2) A test finds repository files
from its own location, never through the installed package; the members are
installed as wheels (REL-2.5). (3) Consumers' contract tests use the
producer's public `<package>.testing`, which the producer ships in its wheel
(DEV-10.6, REL-6.5).

**Why.** Develop carries `0.8.0.dev0` (REL-1.1), which PEP 440 puts below
`0.8.0`; Retman and Archiwista accepted `>=0.8.0,<0.9` and refused Kartograf's
head: nine Retman tests and 156 of Archiwista's failures came from that alone,
while the commit they pinned still said `0.8.0` and hid it. Kartograf and
Archiwista located their repository through `<package>.__file__`; that works
in an editable install and fails in the wheel that REL-2.3 and REL-6.5 test.
Only Retman's IMGWTools half built its stores with a producer's `testing`
module, so a change of format would not break the other consumers' tests
before users.

**Rejected.** Dropping the lower bound, or accepting any `0.8` pre-release
through a second check in each consumer (two ranges to keep equal; the
declared one is the one `uv` resolves). Changing `develop` to carry `X.Y.0`
between releases (REL-1.1 gives the unreleased version a spelling that cannot
be mistaken for the release). Installing the member under test editable in
`verify-candidate` (it tests another artefact than the wheel users get and
hides missing package data, ECO-011). Keeping the tests that use the package
path and skipping them in CI (they stay broken in the wheel check of REL-2.3).

**Consequence.** Retman (`supported_versions` and the checks that read it) and
Archiwista (its Kartograf range and doctor), and any consumer that pins a
producer by commit, change their range before their next pin; Kartograf and
Archiwista change the tests that find their repository through the package;
Archiwista, Retman, Hydraulik and Hydrolog move to the producers' `testing`
modules.

## ECO-054 Projects belong to Archiwista

**Decision.** A project, the record of the work on one task (its area, the
store versions it pins, its activity and its exports), is kept only by
Archiwista, in `archiwista-project.json` (`archiwista-project/1`) in the
project's directory. Kartograf and IMGWTools download, check and keep the
versioned store; they have no project manifest, command, MCP tool or library
function, and each gives the command of a stored version from its metadata
(Kartograf `command_for_file`, IMGWTools `command_for_version`), refusing
with `unsupported` where the metadata does not rebuild the call.

**Amended by ECO-059 (2026-11-13):** for the station data of IMGW-PIB and
ČHMÚ, Archiwista orders the downloads, through Obserwator's library, and
keeps the raw data; Obserwator keeps the harmonized series, catalogs and
analysis results in a data root of its own.

**Amended by ECO-074 (2026-11-15):** Archiwista is a member of the first
release set; its consequence for the set's order no longer applies.

**Why.** The notion was split in three: `kartograf-project/1`,
`imgw-project/1` and Archiwista's projects with access, own data and
snapshots. In the producers' model a pin exists only inside a task and only
after a full run of its command, so data already in the store could not be
pinned without asking the source, and a project had no area, activity or
export. Every new project feature crossed three repositories. Neither
producer had released projects, so removing them breaks no user (ECO-020).

**Rejected.** Keeping the producers' manifests under one Archiwista view (the
split stays and a version is pinned only through a producer's task). A shared
project library imported by every tool (a new dependency between all
projects for a notion only Archiwista presents). Releasing the producers'
projects now and moving them later (the release would publish an interface
only to break it in the next one).

**Consequence.** DEV-19.18 no longer names a `project` command. The registry
drops `kartograf-project/1` and `imgw-project/1` and lists
`archiwista-project/1`; Retman drops its IMGWTools project module; the first
release set tags Kartograf, IMGWTools, Hydrolog and Retman without waiting
for Archiwista, which follows in its own session (REL-5.4).

## ECO-055 One visual identity for every GUI

**Amended by ECO-079 (2026-11-21):** an instance that an operator other than
the author runs may show the operator's logo and name beside the project's
mark, which stays as the favicon and in the top bar.

**Decision.** Every GUI of the ecosystem (Archiwista, Hydrograf, the web GUI
of IMGWTools and any later one) uses the identity in Nogat `design/`: shared
tokens in one plain CSS file, light and dark, with the brand of debever.pl
and the working interface of Archiwista; one mark and one accent pair per
project; Archiwista's shell of top bar, navigation rail and resizable side
panel (DEV-15.3).

**Why.** The same person moves between the GUIs; each looked unrelated
(Archiwista indigo and dense, Hydrograf Apple-style glass, no shared mark),
so every screen had to be learnt again.

**Rejected.** Sharing only the marks (the screens stay unrelated). A shared
CSS framework or component package (a build step in apps that are build-free
under CSP `'self'`, and a dependency between apps).

**Consequence.** Each GUI adopts the identity in its own session and plan;
until then the gap is a deviation in its `CLAUDE.md` (DEV-1.2). A new project
in `ecosystem.yaml` gets its mark and accent pair in `design/`; Nogat's
contract test fails without them.

## ECO-056 Numbers count from main

**Decision.** Only a repository's `main` fixes a number; what `develop` and
topic branches carry binds no user. A version of the standard exists from
its tag `std-X.Y` on Nogat's `main`, and `develop` carries the next one
(HUB-6.1). A document's `<n>` in `<tool>-<kind>/<n>` increments only past a
number released on the producer's `main`; a breaking change to an unreleased
document keeps its number (AGI-4.1). The first standard published to `main`
is 1.0, tagged `std-1.0`: the drafts called 2.0 and 2.1 on `develop` are
1.0, and earlier entries keep those draft names. The shared standards of
2026-01-29, which preceded Nogat and were never on its `main`, are archived
as `legacy/shared-2026-01/`, so 1.0 names one thing.

**Why.** Nogat's `main` holds no standard and `origin` has no tags; read
from `main`, 2.1 would follow no 1.0 or 2.0. Bumping a document number for a
format never released (`archiwista-state/2`) leaves consumers a gap with no
document behind it.

**Rejected.** Keeping 2.1 and explaining the gap (every project would cite
a version that was never published). Calling the legacy shared standards 1.0
(two things named 1.0). Incrementing `<n>` at every breaking change on any
branch (numbers no consumer ever read).

## ECO-057 IMGWTools becomes Obserwator

**Decision.** From v3.0.0 the tool released as IMGWTools 2.1.1 is called
Obserwator: the product, the distribution and import package `obserwator`
(`nogat-obserwator` at ADOPTION_PLAN 6.1, where a final `imgwtools` release
points to it), the command `obserwator`, and every name derived from the
tool: `OBSERWATOR_<KEY>` (`OBSERWATOR_IMGW_API_URL` for a provider
endpoint), `[obserwator]` in `nogat.toml`, `<data_dir>/obserwator`, document
ids `obserwator-<kind>/1`, the marker `obserwator-store.json`, MCP tools
`obserwator_*`, `x-obserwator*`, `ObserwatorError` and its subclasses. The
institute keeps its name: IMGW-PIB, the dataset ids `pl.imgw.*` and
identifiers naming the provider stay. The repository URL and the workspace
directory `IMGWTools` stay until the repository is renamed, so a checkout
is found by the repository's name, not the registry `name` (HUB-3.1).
Dated records keep the old name. On 2026-11-04 the repository was renamed
to `Daldek/Obserwator`; the registry `repo` and the checkout directory
`Obserwator` follow.

**Why.** Decided on 2026-11-03: IMGW-PIB is an institute, not the tool,
which reads ČHMÚ as well. Before the first release from `develop`
is the cheapest time: the only release, 2.1.1 on `main`, has no store and
none of the document ids, which exist only on `develop`, so they are renamed
without an alias or a migration (ECO-056).

**Rejected.** Renaming only the product and keeping `imgw` for the command,
the package and the ids (two names for one tool, and the institute's name
on every identifier). Aliases for the old ids, variables and marker (a
compatibility layer for formats no user has, ECO-056). Renaming the
repository in the same step (every URL in every repository changes at once;
it is renamed later).

**Consequence.** Producers first (HUB-5.2): Nogat, then Obserwator, then
Archiwista, Retman, Hydraulik and Hydrolog, then the frozen Kartograf
(`STORE_MARKERS`) and Hydrograf (documents only; its pin and imports of
`imgwtools` stay until after its v0.5.0).

## ECO-058 GUIs link to each other and hand off one way

**Amended by ECO-095 (2026-11-25):** stage 2 is Latarnik, an optional
project of its own in front of the tools' servers, which it reaches over
HTTP; nothing runs in its process, so hosting the GUIs as modules and the
entry point group `nogat.gui` retire, and its levels 1 and 2 have no
sign-in and no frames.

**Amended by ECO-120 (2026-12-23):** stage 2 is Latarnik, the required front of
a public deployment; the kit's GUI components and the regulamin are Latarnik's,
and `design/kit/` keeps the API page.

**Decision.** The GUI platform comes in two stages. Stage 1: every GUI of the
ecosystem shows the kit's app menu, which leads to the other GUIs the
deployment configures in `[nogat.gui]` of `nogat.toml`, and hands data off by
file and clipboard through the kit's `nogat-handoff.js` (DEV-15.4, DEV-15.5).
The kit lives in Nogat `design/kit/` beside the tokens: plain files copied
byte for byte, which `drift` checks by hash (DEV-15.6). Nogat runs no GUI;
one window with one sign-in is stage 2, a new project with its own
repository that copies the kit like every other GUI.

**Why.** Decided on 2026-11-12. No GUI linked to another, and
the hand-off ran through three implementations that differed in file name,
text and clipboard behaviour, while Archiwista's copy of `handoff-1` fell
behind unseen. Links and one hand-off take about ten sessions and stay useful
under a hub; the hub with frames, a proxy and one sign-in takes over thirty.

**Rejected.** Nogat hosting the GUIs (the standard's repository would carry a
web server and a sign-in). Each GUI writing its own menu (a fourth copy of
the same code). Addresses in the registry (they differ per deployment,
HUB-2.4). The kit in the hub's repository (every GUI would depend on an app).

**Consequence.** Each GUI adopts the kit in its own session; until then the
gap is a deviation in its `CLAUDE.md` (DEV-1.2).

## ECO-059 Station data: raw in Archiwista, harmonized in Obserwator, computed by Hydrolog

**Amended by ECO-084 (2026-11-23):** Obserwator's commands run by the
deployment's user systemd timers write the raw root beside the downloads
Archiwista orders; operational data are archived as captures; the backup
copy of the raw and data roots is the deployment's `rsync` timer, documented
by Obserwator, not an Archiwista job.

**Amended by ECO-095 (2026-11-25):** Obserwator calls Hydrolog's program or
server and does not import it: the analyses a person asks for run as jobs of
`hydrolog server` where the deployment sets its URL, the program otherwise,
and `analyses build` always runs the program.

**Amended by ECO-113 (2026-12-12):** in a deployment Archiwista, on the host
of the data, is the only writer of the raw root: every download into it,
scheduled or by hand, is an Archiwista `download` job calling Obserwator's
command, and the deployment's timers no longer write it (the captures of
current data stay on the computing host until it is decided). The
backup copy of the data root is its one copy under `<data_dir>/obserwator`,
pushed by the computing host after its builds, which is also Archiwista's
view of it.

**Decision.** For the hydro-meteorological station data of IMGW-PIB and
ČHMÚ each project has one role. Archiwista orders every download and keeps
the raw data (the archives as published with their sidecars, the archived
station metadata, the PMAXTP cells) in a raw root of the `obserwator-store/1`
layout; the download code stays Obserwator's library, which Archiwista calls
into that root. Obserwator reads the raw root without writing it, parses it
into harmonized series and station catalogs in a data root of its own,
stores there the results of the analyses, and serves both (GUI, files, REST,
MCP); Obserwator holds the production data root, and Archiwista keeps a
backup copy of the whole data root. Hydrolog computes every analysis;
Obserwator starts Hydrolog's program and does not import it. Everything is
computed once, at the start; once a year, when IMGW-PIB and ČHMÚ publish new
packages, they are downloaded and the data root is rebuilt and recomputed. A
result for a subset a person chooses is computed on the fly and never
stored. Operational data, such as IMGW-PIB's warning and alarm levels, are
not archived. Kartograf's data and roles do not change.

**Why.** Decided on 2026-11-12 and 2026-11-13. One Obserwator store held
the raw archives, the series, the catalogs and the PMAXTP cells, so a public
Obserwator would carry every raw archive; Archiwista already ordered its
downloads through Obserwator's library; and analyses of the station data
had no home, as Obserwator's PRD and Archiwista's scope both leave
statistics to Hydrolog.

**Rejected.** Moving the download code to Archiwista (about 7,900 lines and
their tests move, and the archive contracts leave the code that writes
them). One root with each project's directories (a public Obserwator would
carry every raw archive). Obserwator computing the simple analyses itself
(two codes for one number). Obserwator importing Hydrolog (Hydrolog is not
on PyPI and depends on Obserwator optionally). Every result computed on
request (the cost on a small server). Storing the results of a person's
subsets (data no one asked to keep).

**Consequence.** ECO-054's producers that download, check and keep the
versioned store are, for these data, Obserwator's library called by
Archiwista and Archiwista's raw root. Obserwator, Archiwista and Hydrolog
change in their own sessions, producers first (HUB-5.2); until then the
registry lists the new edges as `planned`.

## ECO-060 Every product carries the providers' attribution

**Amended by ECO-064 (2026-11-13):** a GUI view shows one compact strip with
S, P, PS, PP and the short form CK of C, and the full lines and terms in a
dialog behind „Źródła i warunki”; products keep the full lines.

**Amended by ECO-065 (2026-11-13):** the terms-of-use notice N and the line
H are gone; `terms_notice` holds only the links RD, RH and RK, each naming
the terms it links.

**Amended by ECO-068 (2026-11-13):** products with GUGiK, ISRIC SoilGrids or
ČÚZK data carry G, SG or Z, after CP in the order of the lines, and a GUI
view's strip shows them as GK, SK and ZK.

**Amended by ECO-082 (2026-11-21):** a CSV carries the lines in its trailing
columns `attribution` and `terms_notice` only; no column a project had
before repeats them.

**Amended by ECO-084 (2026-11-23):** operational data are kept as captures
of a labelled, unverified tier and served to the public only at the
operator's decision per source (DEV-20.8).

**Amended by ECO-086 (2026-11-23):** products with CAMELS-PL data carry L
and LP, with S and P for what came from IMGW-PIB, E and the terms line RE
for what is derived from E-OBS, and D for what is derived from G2DC-PL+
(DEV-20.12).

**Amended by ECO-087 (2026-11-23):** the lines are one table of provider
lines that DEV-20.4 orders, a new provider a row of it; the line of a
provider it does not hold, declared by a deployment, follows them.

**Amended by ECO-088 (2026-11-24):** what CAMELS-PL took from IMGW-PIB and
what is derived from it carry the terms line RD with S and P (DEV-20.7,
DEV-20.12).

**Amended by ECO-092 (2026-11-24):** products with PIG-PIB data carry W,
WP once processed, and the terms line RW (DEV-20.7, DEV-20.13).

**Amended by ECO-094 (2026-11-25):** a clipboard copy holds the values only,
the lines beside its button, and a desktop GIS layer carries them in its
metadata (DEV-20.5).

**Amended by ECO-100 (2026-11-30):** L is the citation CAMELS-PL's data
description asks for, its authors and title filled per release, in full on
every surface but the strip (DEV §20, DEV-20.12).

**Amended by ECO-104 (2026-12-06):** products with Copernicus Marine's
Baltic in situ data carry CM, the credit of its licence's 2.4(a), shown in
full on a GUI's strip, and a deployment serving them keeps records of their
use (DEV-20.14).

**Amended by ECO-136 (2026-12-25):** products with data of ČHMÚ's CAMELS-CZ
carry LC and LCP, with C and CP for what came from ČHMÚ and EL for what is
derived from ERA5-Land (DEV-20.17).

**Decision.** Every product made with data of IMGW-PIB or ČHMÚ carries the
lines their terms prescribe, verbatim, on every surface (DEV §20): S and P
for data of danepubliczne.imgw.pl and hydro.imgw.pl, with H naming the
hydrological service; PS, PP and the monograph M for PMAXTP; C and CP for
ČHMÚ. Products with IMGW-PIB data also show the notice of its terms of use
with the addresses of the terms that apply. JSON documents, results and
`nogat-handoff/1` carry the lines in two optional arrays of strings,
`attribution` and `terms_notice`, so a consumer shows them and carries them
on; the hand-off stays `/1` (AGI-4.1). Operational data of hydro.imgw.pl
are only shown live, never stored; its station locations are reference data
that may be kept with their lines (DEV-20.8, decided on 2026-11-13).

**Why.** The providers' terms as read on 2026-11-13: §5 ust. 1, 3 and 4 and
§2 pkt 3 of the IMGW-PIB terms (https://danepubliczne.imgw.pl/regulations),
ust. 1 and 2 of the PMAXTP terms, the terms of the hydrological service
(https://hydro.imgw.pl/#/regulamin) and CC BY 4.0 §3(a)(1) of ČHMÚ's open
data. Results pass through several tools (PMAXTP from Obserwator into
Hydrolog, Hydrograf and Hydraulik), and a line lost on the way is a breach in
the last product.

**Rejected.** The lines in `provenance` (it holds keyed origins, not text a
person reads). Objects with a provider, a data set and texts (lines equal
byte for byte merge without them, and the consumer only shows text). The
lines in an About page or a tooltip only (the terms bind the product
itself). One English wording (the terms prescribe the Polish sentences).

**Consequence.** Each project applies DEV §20 in its own branch and copies
the new `handoff-1.schema.json` byte for byte (DEV-15.6); until then a copy
of today accepts both fields as unknown.

**Amended by ECO-138 (2026-12-27):** products with GUGiK's or ČÚZK's data carry G or Z once the data
were processed, and GO or ZO on a file as published.

## ECO-061 Every GUI serves one regulamin from Nogat's template

**Amended by ECO-062 (2026-11-13):** the public GUIs are Hydrograf, Hydrolog
and Obserwator, used without signing in, and Archiwista serves no terms; the
template keeps blocks for data sources only, states fixed rules for logs,
statistics, cookies and „Zgłoś uwagę”, and names its processor in two fields.

**Amended by ECO-070 (2026-11-14):** „Regulamin” is linked from the app
menu, the foot of the left rail and the welcome window, not from a footer.

**Amended by ECO-079 (2026-11-21):** an instance that an operator other than
the author runs serves the operator's own regulamin, drafted from the kit's
`nogat-terms-operator.md`, in place of regulamin 1.0.

**Amended by ECO-101 (2026-12-02):** the terms are served at `terms.html`;
the former path `regulamin.html` answers `308` to it (DEV-15.7).

**Decision.** A GUI open to other people serves its terms at
`regulamin.html`, filled from the kit's template `nogat-terms.md` and the
`nogat-terms.html` generated from it, and links „Regulamin” from every view
and from the app menu (DEV-15.7). The template is Polish, carries the lines
of DEV §20, and has fields filled from `[nogat.operator]` and `[nogat.gui]`
of `nogat.toml` and from the project, and blocks a project keeps for its data
sources and the personal data it processes. The filled page is plain HTML
without a script.

**Why.** Decided on 2026-11-13: every GUI needs terms. A service
offered to others by electronic means needs terms (art. 8 of the Polish act
on electronic services), the person whose data it processes must be told
what and why (RODO art. 13), and the providers' terms bind whoever reuses
their data. One text written once keeps four GUIs consistent.

**Rejected.** Terms written by each project (four texts drifting apart).
Filling in the browser from a JSON file (a legal page should read without a
script). One page served by Nogat (Nogat runs no GUI, ECO-058). The link only
in the app menu (it is not drawn without another GUI).

**Consequence.** Each GUI adopts the template in its own session; the
operator sets its identity, contact and retention periods in `nogat.toml`
before a deployment is opened to others.

## ECO-062 Public GUIs: no sign-in, no stored IP addresses, regulamin 1.0

**Amended by ECO-063 (2026-11-13):** no log of a public GUI holds an IP
address, error and application logs included; the regulamin names the
operator's mail service and may name the processor's cookie against bots,
in three more keys of `[nogat.operator]`.

**Amended by ECO-066 (2026-11-13):** every server logs as DEV §12 says; the
access log keeps the class of the User-Agent, not the User-Agent.

**Amended by ECO-070 (2026-11-14):** no footer or status bar shows the
statement; it opens § 3 of the regulamin only.

**Amended by ECO-079 (2026-11-21):** the statement of DEV-15.8 and regulamin
1.0 belong to the instances the author runs.

**Decision.** Hydrograf, Hydrolog and Obserwator are public GUIs: anyone
uses them without signing in, and Cloudflare Access guards only the parts the
operator alone uses, so no user's e-mail address is collected. Archiwista is
the operator's private tool behind Access and serves no terms. A public GUI
shows a statement of what the services are in every footer
(DEV-15.8); limits requests per IP address, held in memory only, with `429`
and `Retry-After` (DEV-15.9); logs requests without IP addresses and keeps
the logs 14 days (DEV-15.10); counts visitors by a hash of IP address and
User-Agent under a daily salt kept in memory, stores daily totals only and
sets no cookie (DEV-15.11); and takes „Zgłoś uwagę” reports without contact
fields, in one format, kept until handled (DEV-15.12). The regulamin becomes
version 1.0, one version and one date for the three services: the operator,
a private person named in `nogat.toml`, is reached by e-mail only; the
processor that carries the traffic is two fields, so leaving Cloudflare
changes values, not text; the act on electronic services is not invoked,
since the operator acts outside any gainful or professional activity (its
art. 2 pkt 6); liability is excluded except for intentional damage (art. 473
§ 2 KC); RODO requests are answered within a month (art. 12 ust. 3) and other
reports as time allows; a complaint goes to the President of UODO; a new
version takes effect on publication, and a change history at the end links
the template's history in Nogat.

**Why.** Nine decisions taken on 2026-11-13 on the template of ECO-061.
Data a service never keeps need no retention period, no answer to an
access request and no consent banner; an address held only for a rate window,
or hashed under a salt gone the next day, protects the service and counts its
use without following anyone. One statement and one text keep the three
services saying the same, and one report format lets the operator read every
GUI's reports the same way.

**Rejected.** Cloudflare Access for every user (each would sign in with an
e-mail address the operator then processes, and the services are meant to be
public). Access logs with IP addresses (the limit and the statistics need
them only in memory). Analytics with cookies or a third party (a consent
banner and transfers for counts the server makes itself). A contact field in
„Zgłoś uwagę” (personal data a report does not need; e-mail serves whoever
wants an answer). One answer time for every report (one person runs the
services; RODO's month stays for data requests). Retention and Cloudflare
Access as deployment fields (one period, and no sign-in, in every public
GUI). A postal address of the operator or of UODO (e-mail and the office's
web address serve instead).

**Consequence.** ECO-061's blocks for Cloudflare Access, accounts, the
session cookie and the feedback form, the derived block for no cookies and
the retention field are gone; kit 0.3.0 carries regulamin 1.0. Hydrograf,
Hydrolog and Obserwator adopt DEV-15.7 to DEV-15.12 in their own branches,
Obserwator gaining „Zgłoś uwagę”; the operator sets `[nogat.operator]` and
one `terms_effective` before the three are opened.

## ECO-063 Regulamin 1.0 after its review: no IP address in any log

**Amended by ECO-066 (2026-11-13):** nginx keeps no error log instead of one
at `crit`, which still names the client of a failed TLS handshake; § 8 ust. 3
says what reaches the journal and that the access log keeps only the kind of
program.

**Decision.** Before its first publication, regulamin 1.0 is replaced by the
shortened text of a legal review of 2026-11-13, with the decisions taken on
it, in kit 0.4.0; the version stays 1.0, since no GUI has published it. No
log of a public GUI or of its proxy, access, error or application, holds the
client's IP address (DEV-15.10): nginx logs the rejections of its limits
below the level of its error log, and the app's loggers name no client. The
processor's sentence covers the whole traffic, the IP address included, and
the processor's own security logs. § 3 says the service is not a service of
IMGW-PIB, ČHMÚ or another provider and shows their data processed, instead
of denying that the data are theirs. Three keys join `[nogat.operator]`
(DEV-18.1): `mail_provider`, the service holding the operator's mailbox,
named in § 8; `mail_transfer`, the sentence on its processing outside the
EEA; and `processor_cookie`, the sentence on a cookie the processor sets
against bots, empty while it sets none. The operator stays a private person
outside any gainful or professional activity, and liability stays excluded
except for intentional damage.

**Why.** The review found that nginx writes the client's address to its
error log when `limit_req` rejects a request and that tracebacks may carry
it, which would make the regulamin's „nie zapisuje adresów IP” untrue
(RODO art. 5 ust. 1 lit. a, art. 13); that Cloudflare processes more than
addresses; and that the mailbox is a recipient of personal data (art. 13
ust. 1 lit. e). A shorter text loses no protection and is read.

**Rejected.** A regulamin that admits addresses in the error log for 14 days
(the operator keeps the promise and changes the logs instead). Gross
negligence beside intent in the exclusion of liability. A hosting processor
(the server is the operator's own hardware). The cookie sentence fixed in
the text (the processor's settings are not yet known, and the text must
stay true either way). A postal address (the operator acts outside any
gainful or professional activity).

**Consequence.** Kit 0.4.0. Hydrograf, Hydrolog and Obserwator adopt the
wider DEV-15.10 with the rest of ECO-062; the operator sets the three keys,
checks the Cloudflare zone and keeps a one-page register of processing.

## ECO-064 One compact strip of provider lines per GUI view

**Amended by ECO-065 (2026-11-13):** the dialog holds the lines and the
links RD, RH and RK, without H and N.

**Amended by ECO-068 (2026-11-13):** the strip also holds GK, SK and ZK, the
short forms of G, SG and Z, and the dialog G, SG and Z.

**Amended by ECO-070 (2026-11-14):** the welcome window's „Regulamin
serwisu” is its only regulamin link, and no footer reaches the dialog.

**Amended by ECO-080 (2026-11-21):** on a screen up to 860 px wide the strip
folds to one line, unfolded in place by „więcej”.

**Amended by ECO-087 (2026-11-23):** after the kit's own lines the strip
shows the lines the GUI declares for it (`screen-lines`), such as the line
of an operator's own network.

**Amended by ECO-092 (2026-11-24):** the strip also holds WK, the short
form of W, between CK and GK.

**Amended by ECO-100 (2026-11-30):** the strip shows CAMELS-PL's L, which a
GUI declares in `screen-lines`, as its short form LK.

**Amended by ECO-104 (2026-12-06):** the strip shows Copernicus Marine's
CM, which a GUI declares in `screen-lines`, in full.

**Decision.** A GUI view shows the providers' lines once, in one compact
strip of 12 px muted text, not under every panel, card, chart or popup
(DEV-20.5). The strip holds only the sentences the providers require on the
product, S and P for IMGW-PIB data and PS and PP for PMAXTP, with ČHMÚ in
the short form CK, „Źródło: ČHMÚ, CC BY 4.0”, linked to its open-data site
and the licence; each once in the order of DEV-20.4. It ends with „Źródła i
warunki”, a dialog with every line (H, M, the full C and CP included), the
terms notice N with RD, RH and RK, and „Regulamin” where the GUI serves one;
a GUI's welcome window shows the same on the first visit. The strip takes at
most two lines at 1440 px for one IMGW-PIB family with ČHMÚ, and a third
only in a view with both IMGW-PIB families (the five sentences measure 3306 px
at 12 px Lato, more than two lines of 1440 px). Files, exports, images, print
views, hand-offs and `attribution` and `terms_notice` keep the full lines.
The kit's `<nogat-sources>` (kit 0.5.0) derives the strip from the full
lines, so a GUI passes the API's arrays unchanged.

**Why.** As of 2026-11-13 the lines took too much of every GUI, Obserwator's
most, about six lines under the map and a block under every
card of its station panel. The legal floor stays: §5 ust. 3 and 4 of the
IMGW-PIB terms and ust. 1 and 2 of the PMAXTP terms require their sentences
on the product itself, so they stay on screen verbatim; CC BY 4.0 §3(a)(2)
lets the attribution be given in any reasonable manner, a link to a page
with the full information included, so ČHMÚ's line shrinks to a linked
short form; H, M, CP, N and the terms' addresses are not sentences the terms
require beside the data and move one click away.

**Rejected.** The lines in a tooltip, a footer link or the regulamin only
(the IMGW-PIB and PMAXTP sentences belong on the product). Shortened or
merged IMGW-PIB sentences, such as S dropped because PS starts with it (PS
names klimat.imgw.pl as the source, untrue of station data). Text below
12 px (the five sentences still need three lines at 11 px). One strip per
panel or card (the clutter this decision removes).

**Consequence.** DEV-20.5 and DEV-20.7 are amended and kit 0.5.0 ships
`<nogat-sources>`. Hydrograf, Hydrolog, Archiwista and Obserwator replace
their per-panel lines with one strip per view in their own branches.

## ECO-065 Products link the providers' terms and never restate them

**Amended by ECO-104 (2026-12-06):** a regulamin's source block also names
a duty that the provider's licence asks to be passed on to its users,
quoted in the licence's own words: Copernicus Marine's records of use
(2.6).

**Decision.** A product carries only what the providers require verbatim and
links to each provider's own terms, never a summary or paraphrase of them.
The terms-of-use notice N („Dane IMGW-PIB można wykorzystywać
nieodpłatnie…”) is dropped everywhere. H („Dane pochodzą z serwisu
hydrologicznego IMGW-PIB https://hydro.imgw.pl”) is dropped too: neither
the IMGW-PIB terms nor those of hydro.imgw.pl require it, and S and P with
RH cover data of hydro.imgw.pl. The terms lines become plain links named
after the terms they open: RD „Regulamin danych IMGW-PIB:
https://danepubliczne.imgw.pl/regulations”, RH „Regulamin serwisu
hydrologicznego IMGW-PIB: https://hydro.imgw.pl/#/regulamin”, RK
„Regulamin danych PMAXTP: https://klimat.imgw.pl/opady-maksymalne”, and
`terms_notice` holds only them; ČHMÚ needs none, since C names the licence
with its link. S, P, PS, PP, M, C, CP and the on-screen CK are unchanged.
The regulamin's source blocks keep the provider's name, the required lines
and the link to its terms or licence; the block `imgw-terms` and every
description of what a provider allows are gone, and § 5 and § 6 say once
that use of data taken from the service is governed by the providers' terms
linked in § 5. The statement of what the services are (ECO-062, DEV-15.8),
in the footer and § 3, stays: it describes the service, not a provider's
terms. Regulamin 1.0, still unpublished, is revised in place in kit 0.6.0.

**Why.** Decided on 2026-11-13: wherever possible, products refer to the
data provider's terms, and their own text is kept to a minimum. N was our
paraphrase and mis-stated §3 ust. 2 of the IMGW-PIB terms: its example
„planowanie w gospodarowaniu wodami, art. 317 Prawa wodnego” was our pick,
and „art. 317” shortened „art. 317 ust. 1”. A link cannot drift from the
text it opens; a summary can. H was not required (the legal review of
2026-11-13 noted it).

**Rejected.** A corrected N (still our wording of terms that only the
provider's text states bindingly). Dropping `terms_notice` and putting the
links in `attribution` (the IMGW-PIB lines and the links serve different
purposes, and every project already carries both arrays). One line linking
all IMGW-PIB terms (each product names only the terms of the data it holds).
A terms line for ČHMÚ (C already links the licence).

**Consequence.** DEV §20 loses H and N, DEV-20.4 orders S, P, PS, PP, M, C,
CP, and DEV-20.7 forbids restating a provider's terms; kit 0.6.0 carries the
shortened regulamin and `scripts/terms.py` loses the derived block. The
`handoff-1.schema.json` examples carry RK alone in `terms_notice`; the
hand-off stays `/1`. Obserwator, Hydrograf, Hydrolog, Archiwista, Hydraulik
and Retman change their constants and tests in their own branches and copy
kit 0.6.0 and the schema; files already written with H or N are rewritten
when next produced, never edited by hand.

## ECO-066 One logging convention for every server, without root

**Amended by ECO-106 (2026-12-06):** a tool on Szkarpawa's server takes
`nogat_logging.py` through Szkarpawa (DEV-12.9).

**Amended by ECO-125 (2026-12-23):** a deployment's job, which answers no HTTP,
logs to the journal of its unit, kept 14 days by one setting of the host; a
server's logs stay as decided here.

**Decision.** Every server of the ecosystem, Hydrograf, Hydrolog's GUI,
Obserwator's GUI and REST server and Archiwista, logs the same way (DEV-12.4
to DEV-12.9): access, application and lifecycle records in one JSON Lines
format, `nogat-log/1`, with fixed keys and no other; daily files
`<state_dir>/<project>/logs/<kind>-YYYY-MM-DD.jsonl` that the server itself
deletes once 14 days old, at start and at 00:00 UTC; on standard output and
error only lifecycle records and errors reduced to their type; uvicorn's
access log off and the app's middleware writing it; nginx without logs of
its own; Docker's `local` driver capped at three files of 1 MB. No log holds
an IP address, a cookie, a credential header, a request body or an uploaded
file's name; the User-Agent becomes a class, `browser`, `bot`, `script` or
`none`; query parameters that may carry personal data keep only their name;
the request id never reaches the client. `state_dir` joins `[nogat]`
(DEV-18.1), by default `platformdirs.user_state_path("nogat")`, mounted into a
container. The reference module `standards/reference/nogat_logging.py` with
the schema `schemas/log/record-1.schema.json` implements it; both are copied
byte for byte and reported by `drift`. Regulamin 1.0, still unpublished, is
revised in place in § 8 ust. 3 (kit 0.6.1).

**Why.** Decided on 2026-11-13: logging is unified across every application
and defined in Nogat. Four servers logged four ways, Hydrograf's nginx and
API to the system journal, Hydrolog one line per request to the user
journal, Obserwator's GUI to files of its own and its mockup uvicorn's lines
with client addresses to the user journal, and both journals keep entries
without a time limit. A time limit in journald needs root and changes the
whole host, so each server deletes its own files, and what reaches the
journal or Docker names no request. A full User-Agent with a time and a path
can single out a person (the legal review of 2026-11-13); its class still
tells robots, scripts and browsers apart. nginx names the client in errors of
a request at every level, `crit` included for failed TLS handshakes on a
server that terminates TLS itself, as a server outside Cloudflare does; the
app sees every request worth a record, pages included through
`X-Accel-Redirect`.

**Rejected.** `MaxRetentionSec` in journald (root, the whole host;
Hydrograf's `docker/journald.conf` was never installed). nginx writing daily
files that the API deletes (its `log_format` cannot drop query parameters,
write `duration_ms` or a time in UTC with `Z`, and would be a second writer
of one format). The full User-Agent (personal data the operation does not
need) and none at all (robots not told apart). `error_log` at `crit` (TLS
errors name the client). Logs in `data_dir` (state, not data to back up).
Docker's `journald` or `json-file` drivers (no time limit; `json-file` grows
without `max-size`). The request id in a response header (a person could
quote it and tie a record to themselves).

**Consequence.** DEV-15.10 points to DEV §12, amending ECO-062 and ECO-063;
kit 0.6.1 carries the revised § 8 ust. 3. Hydrograf, Hydrolog, Obserwator and
Archiwista copy the module and the schema and migrate in their own branches;
the journal entries written before the migration are removed.

## ECO-067 One admin panel for every GUI

**Amended by ECO-098 (2026-11-28):** a deployment protects `/api*/admin/*`
instead of `/api/admin/*`, one pattern for the admin API of every version.

**Amended by ECO-117 (2026-12-14):** a path under the admin API that no admin
route serves checks the key first and answers `404 not_found` with a valid key.

**Amended by ECO-121 (2026-12-16):** the key is read from
`<config>/nogat/keys/<project>-admin.key` or the file
`<PREFIX>ADMIN_API_KEY_FILE` names, and from `<PREFIX>ADMIN_API_KEY` only for
a person's one-off command.

**Decision.** A GUI that stores reports or statistics serves its admin panel
at `/admin/` and its admin API under `/api/admin/`, an app's own API prefix
kept (Archiwista's `/api/v1/admin/`), and no other admin path, so a
deployment protects exactly `/admin`, `/admin/*` and `/api/admin/*`
(for instance by Cloudflare Access). Every admin route checks
`X-Admin-Key` in constant time against `admin_api_key`, read per request from
`<PREFIX>ADMIN_API_KEY` or the file `<PREFIX>ADMIN_API_KEY_FILE` names
(Hydrograf no prefix, Hydrolog `HYDROLOG_`, Obserwator `OBSERWATOR_`); a
refusal is `401 unauthorized` with the reason `admin_key_not_configured`,
`admin_key_missing` or `admin_key_invalid`; no key is generated and none is
logged; an app with accounts checks its own role instead and keeps the rest.
Every panel is the kit's `<nogat-admin>` (kit 0.7.0): „Zgłoszenia”,
„Statystyki” and „Stan” on one core API of five routes, the same in every
GUI, then the app's own functions as further sections with routes of their
own under `/api/admin/`; each view also works alone inside an app's own
view. The page is the operator's, not a public view: no footer statement,
regulamin link, app menu or stats count, `noindex`, `Cache-Control:
no-store`, CSP `'self'`, the rate limit kept (DEV-15.13).

**Why.** Decided on 2026-11-13: the operator handles each GUI in the same
place and the same way. Each GUI did it differently. Hydrograf
had a Bootstrap page at `/admin.html`, the only Bootstrap page of the app,
with reports, resources, DEM bootstrap, cleanup and uploads, and without a
configured key it drew a random one and logged it. Hydrolog had a Preact page
at `/admin/` with reports only, its key read per request, `401
admin_key_not_configured` without one. Obserwator had no page: its reports
were read with `jq` from `feedback.jsonl`, a deviation from DEV-15.12
recorded in its `CLAUDE.md`. Archiwista showed reports in a view of its own
behind its accounts. Four paths, four sign-ins and three ways to read the
same report format left four things to protect and learn; a key written to a
log is a secret in every copy of the log.

**Rejected.** Each GUI keeping its own panel (the four ways above). A key
generated when none is set (Hydrograf's, written to its log; without a key
the routes refuse with `admin_key_not_configured`). Left out of the
decision: logs in the panel (the unified logging writes files the operator
reads directly), accounts for the public GUIs, and one admin across the GUIs
(the GUI hub, stage 2 of ECO-058).

**Consequence.** DEV-15.13 is new; DEV-15.12 sends its operator routes to
it, and DEV-15.4, DEV-15.7, DEV-15.8 and DEV-15.11 name the admin page as
the exception it was: the operator's, not a public view. Kit 0.7.0 ships
`nogat-admin.js` and `nogat-admin.css`. In their own branches Hydrolog
replaces its Preact page with the kit and adds `stats` and `status`;
Hydrograf moves `/admin.html` to `/admin/` on the kit, rewrites its own
sections on the tokens with `adminFetch`, folds its dashboard into `status`,
drops Bootstrap and its generated key; Obserwator gains
`OBSERWATOR_ADMIN_API_KEY`, the routes over `feedback.jsonl` and the page,
and drops the deviation and its `jq` instructions; Archiwista shows
`<nogat-admin-feedback>` in its own view behind its accounts. A deployment
sets each key and Cloudflare Access on the three paths.

## ECO-068 Regulamin 1.0 corrected in place; GUGiK, ISRIC and ČÚZK lines

**Decision.** Regulamin 1.0, published in Hydrograf and Hydrolog on
2026-11-13, is corrected and published again under the same number;
`terms_effective` becomes the day of the republication, from which any
change raises the version. The block `gugik` names „Główny
Urząd Geodezji i Kartografii – GUGiK” and links GUGiK's conditions of reuse
instead of the geoportal's terms; the block `esri` is gone and `copernicus`
stays for a later GUI; § 8 ust. 5 says that the basemap and the map layers
of other providers come to the visitor's browser from their servers, and a
GUI loads no script, style or font from another server (DEV-15.7).
„Historia zmian” links the template's history on `develop`, where the
published text lives. DEV §20 gains G for GUGiK data, SG for ISRIC
SoilGrids and Z for ČÚZK (DEV-20.9 to DEV-20.11), after CP in the order of
DEV-20.4, with the strip forms GK, SK and ZK that `<nogat-sources>` derives
from them as it derives CK from C, one GK naming the products of every G of
a view; a basemap loaded live from GUGiK is credited on the map
(„Ortofotomapa © GUGiK”). Kit 0.6.2.

**Why.** The published text was untrue in three places and linked terms
that do not bind: Hydrograf's results and files from GUGiK data (NMT,
BDOT10k) and SoilGrids carried no source line, though pkt 1 and 2 of
GUGiK's conditions of reuse
(https://www.gov.pl/web/gugik/ponowne-wykorzystanie-informacji-sektora-publicznego)
require its full name, the time the data were created and acquired and a
note that they were processed, and CC BY 4.0 the creator, the licence and a
note of changes; those conditions, not the geoportal's terms, bind reuse;
Hydrograf's pipeline uses no CORINE (its ADR-061), and Esri's basemaps may
be used only with Esri software or an ArcGIS subscription
(https://www.esri.com/content/dam/arcgisonline/docs/tou_summary.pdf), which
Hydrograf has not; and the flood map overlay of wody.isok.gov.pl and the
script CDNs unpkg.com and cdn.jsdelivr.net also received the visitor's IP
address. Obserwator's borders come from PRG and RÚIAN instead of Natural
Earth (decided on 2026-11-13), which needs GUGiK's and ČÚZK's lines.
`main` changes only at a release, so the history it linked did not hold the
published text.

**Rejected.** Version 1.1 (the 1.1 of the logging branch was dropped
before it was pushed). A terms line for GUGiK, ISRIC or
ČÚZK (§ 5 of the regulamin links GUGiK's conditions; SG and Z name their
licence). The block `esri` kept for a later GUI (no GUI uses Esri). Scripts
from CDNs named in § 8 ust. 5 (vendored files give nobody the address). One
GK for each G (a view's strip names each GUGiK product once).

**Consequence.** DEV-20.4, DEV-20.5 and DEV-20.7 are amended, and with them
ECO-060 and ECO-064; kit 0.6.2 carries the corrected regulamin and the strip
forms. Hydrograf takes GUGiK's orthophoto instead of Esri's imagery, drops
`copernicus` and `esri`, vendors its CDN files and carries G and SG;
Obserwator builds its borders from PRG and RÚIAN and keeps `gugik` and
`cuzk`; Hydrolog copies kit 0.6.2; Hydrograf and Hydrolog publish the
corrected text on one day, Obserwator at its switch.

**Amended by ECO-138 (2026-12-27):** G and Z are for processed data; a file as published carries GO
or ZO, whose short forms are GK and ZK too.

## ECO-069 Info texts of a GUI

**Decision.** Every info text of a GUI, behind „(i)”, in a help popover or in
a section's „Objaśnienie metod”, has one shape (DEV-15.14): a definition of
one or two sentences, then, where they apply, the formula with its symbols
and units, how to read the value and the sources. It is Polish, impersonal
and descriptive, „Ty” only in an instruction as in the regulamin; it says
nothing of the author's or operator's experience, opinions or past work,
no internal identifier, no development status, no implementation detail the
user cannot act on unless a licence requires it, and no long list of fields
or file contents; it has at most about 400 characters without the formula
and the sources, and a longer explanation of a method goes to the GUI's
guide. Units follow a space, decimals a comma, ranges an en dash.
`design/README.md` shows one example.

**Why.** Decided on 2026-11-14: one standard and no needless
detail. The GUIs explain their values in different shapes: Hydrograf's
entries have up to twelve fields, among them a second paragraph on how
Hydrograf uses the value, and run to several hundred characters; Hydrolog's
have seven; Obserwator and Archiwista explain in titles and short
descriptions. A user who opens two GUIs reads two styles, and detail the
user cannot act on hides the definition.

**Rejected.** Each GUI keeping its own shape (one job, one way). A kit
component for info texts (the rule fixes the content; each GUI keeps its
popover and its formula typesetting). A hard character limit checked by the
gate (the texts live in each GUI's own resources, in different shapes).

**Consequence.** DEV-15.14 is added. Hydrograf, Hydrolog, Obserwator and
Archiwista revise their info texts in their own repositories (DEV-17.5),
moving method detail beyond the limit to their guides.

## ECO-070 The regulamin link in the menu, the rail and the welcome window

**Decision.** A public GUI links „Regulamin”, in a new tab, in exactly three
places (DEV-15.7): the end of the app menu, as before; a small, quiet link
at the foot of its left navigation rail, or of its left navigation where it
has no rail, kept as the last small item where the rail becomes a bottom bar
or sheet on a phone; and its welcome window, where it has one, through the
„Regulamin serwisu” that `fillSources()` writes there, never a second link.
No footer or status bar carries the link or the statement of what the
services are; the statement stays as the opening of § 3 of the
regulamin (DEV-15.8), whose text and version 1.0 do not change. The strip
`<nogat-sources>` and its dialog „Źródła i warunki” with „Regulamin
serwisu” stay as they are.

**Why.** Decided on 2026-11-14: the footer statement takes
space and the link is easy to reach elsewhere. The rail is in every view of
a GUI, so a link at its foot replaces the footer's as the one the app menu,
not drawn without another GUI, cannot be. The provider lines stay on screen,
since § 5 of the IMGW-PIB terms requires them on the product (ECO-064).

**Rejected.** Keeping the footer with the link alone (the space is the
point). The statement in the status bar, the welcome window or a tooltip
(the regulamin says it, one click away). The link only in the menu and the
strip's dialog (the menu is not always drawn, and a dialog about the
providers is not where a visitor looks for the service's terms). A second
link in a welcome window beside „Regulamin serwisu” (one link per place).

**Consequence.** DEV-15.7 lists the three places, DEV-15.8 keeps the
statement in § 3 only, DEV-15.13 and DEV-20.5 lose their footer; the kit
and regulamin 1.0 are unchanged. Hydrograf, Hydrolog and Obserwator remove
their footer statement and link and add the rail's link in their own
repositories (DEV-17.5); Archiwista serves no regulamin.

## ECO-071 Processing lines never name the processing

**Decision.** A processing line states that the data were processed, never how.
CP in DEV §20 is exactly „Dane ČHMÚ zostały przetworzone”, once on a
product with modified ČHMÚ data. P, PP, G, SG and Z already have this form
and do not change. A reader of an older file treats any „Dane ČHMÚ zostały
przetworzone (…)” as CP, irrespective of the words in parentheses, and
deduplicates it with the new line. Kit 0.7.1 includes CP in `LINES`, and
its sources viewer renders the canonical line when reading an old file.

**Why.** Decided on 2026-11-14: a processing line never
describes what was done. One fixed line is shorter, works unchanged across
products and merges without duplicates.

**Rejected.** A parenthetical summary, even a short one (the line then
varies with each producer). Leaving earlier lines unrecognised (old files
must still be readable).

**Consequence.** DEV-20.3 and DEV-20.4, the CP table entry and the ČHMÚ
example in the regulamin change. The regulamin stays version 1.0, corrected
in place (decided on 2026-11-14: only the author raises its version), with
no new `terms_effective`. Producers update their lines and copy kit 0.7.1
in their repositories (DEV-17.5); old files are not edited in place.

## ECO-072 Everything is version 1 until the first release

**Decision.** Until the first official release, Nogat's tag on `main` and
then each project's, every schema, document type, file format, protocol,
the GUI kit and the regulamin are version 1 (REL-1.4). Only the author's
consent changes a version, and only a release with its tag on `main`
confirms one. An agent never raises on its own a repository's package
version, a schema id (`<name>/N`, `<name>-N.schema.json`), a file or
database format number, a protocol number, the kit version or the regulamin
version. The kit, at 0.7.1, becomes `1.0.0` with its files unchanged, and
stays `1.0.0` until the author decides; a GUI's copy is compared with
Nogat's by the hash of each file (DEV-15.6), never by the version.

**Why.** Decided on 2026-11-14. Nothing has been released, so a
number raised on a branch marks no version any user could have, as ECO-056
found for the standard and its documents; the kit's eleven 0.x versions of
2026-11-12 to 2026-11-14 said only that files changed, which the hashes
already say.

**Rejected.** Raising the kit version per change (no copy is compared by
it). Keeping 0.7.1 (the kit would carry a number the author never chose).
Letting agents raise a schema or format number at a breaking change before
the release (AGI-4.1 already keeps an unreleased number).

**Consequence.** REL-1.4; AGI-4.1 raises a released number only with the
author's consent. `design/kit/nogat-kit.json` says `1.0.0`; DEV-15.7
and `design/README.md` refill a GUI's regulamin with each copy of the kit,
not each kit version. Nogat's own schemas are already `/1`. Past entries of
the CHANGELOG and the ECO records keep the kit versions they named.

## ECO-073 Long jobs run outside the agent's session

**Amended by ECO-125 (2026-12-23):** the rule is for an agent's own jobs; a
deployment's jobs are system units on accounts of their own.

**Decision.** A job that may last more than about 10 minutes runs as a user
systemd unit with its output in files, not as a background job of the
agent's session (DEV-17.6). A producer whose long command builds many
independent parts keeps the parts it has finished and resumes from them
after an interruption, where the parts' inputs are unchanged.

**Why.** On 2026-11-15 the agent's session ended during Obserwator's
`analyses build` for the deployment, at station 2332 of 3240 after about
2 hours; the build was the session's background job and ended with it, and
its next start removes the staged stations as leftovers, so the work was
lost. A user unit on a lingering account outlives the session and the
login.

**Rejected.** `nohup` or `setsid` (no state to query, no name). Shortening
the jobs (the deployment needs them whole).

**Consequence.** DEV-17.6. Obserwator resumes an interrupted
`analyses build` from its staged stations in its release 3.0.1.

## ECO-074 The author names the members of a release set

**Decision.** The members of a release set are the active projects the
author names for it (REL-6.1), not every active project with a package. The
first set holds Kartograf, Hydrograf, Hydrolog, Obserwator and Archiwista;
Retman and Hydraulik join a later set. An app among the members, Hydrograf, is
released by its own tag at the set's commits of its producers and is not
installed by `nogat`. Hydrolog's next release is 0.8.0, the version its
`develop` carries (`0.8.0.dev0`).

**Why.** Decided on 2026-11-15. The four GUIs share the kit,
the regulamin and one deployment, so they ship together, and Kartograf is
the producer two of them pin, whose tag their release pull requests need
(REL-2.1, REL-6.6); the rule of `import_name` would have taken Retman,
which waits for its evaluation, and left out Hydrograf, the GUI most users
reach first.

**Rejected.** Membership by `distribution.import_name` alone (the previous
REL-6.1). A registry field for membership (a set is a decision of one
release, not a property of a project).

**Consequence.** REL-6.1. `release-sets/candidate-5/members.toml` records
Kartograf, Obserwator, Hydrolog, Hydrograf and Archiwista. `set check`
still reads every consumer, so it reports Retman's and Hydraulik's pins
until they apply the set in their own repositories. The earlier rule that
the first set tags Kartograf, IMGWTools, Hydrolog and Retman without
waiting for Archiwista (ECO-054), and the members named for that set, are
superseded.

## ECO-075 The catalog summary is its own document

**Decision.** `<tool> commands list --json` and `<tool>_commands_list`
return the summary `<tool>-command-list/1`: one entry per command with at
least `name`, `operation_id`, `summary` and `read_only`, other fields
allowed. `<tool> commands schema --json` and `<tool>_commands_schema` return
the full catalog `<tool>-commands/1`. Nogat's `schemas/agent/` holds
`command-list-1.schema.json` beside `commands-1.schema.json` (AGI-2.4,
AGI-4.1).

**Why.** AGI-2.4 said both commands return `<tool>-commands/1`, while
AGI-5.9 called the list a summary, the registry declared
`<tool>-command-list/1` for Kartograf, Obserwator and Hydrolog, and all
three return it; on 2026-11-04 the wording was left to the standard.
The end-to-end run of 2026-11-15 found the conflict again. The three tools'
lists validate against the new schema unchanged.

**Rejected.** A full catalog from `commands list` (an API change in three
producers before their release, and every command's options in the first
answer of a discovery, against AGI-5.9). No schema for the summary (a
document nobody validates drifts, ECO-050).

**Consequence.** AGI-2.4, AGI-4.1. The tools copy the new schema with the
next copy of `schemas/agent/` and validate their list in contract tests;
`drift` reports the copy. No document changes its number (REL-1.4).

## ECO-076 Nogat starts at 0.1.0

**Decision.** The first `nogat` release, the first release set, is tagged
`v0.1.0`, and `develop` carries `0.1.0.dev0` until then (REL-1.1). `nogat`
stays `0.y` until every tool of the ecosystem is in a set, the tools are
stable and users have tested them; only then, and only by the author's
decision, is a release `1.0.0`. Until then HUB-7.4 numbers each release
within `0.y`. The standard's own version, 1.0 with its tag `std-1.0`
(HUB-6.1, ECO-056), is a separate number and does not change.

**Why.** Decided on 2026-11-16: Nogat is still in development,
and a `1.0.0` would promise users a stability that neither the set nor
its tools have yet. In `0.y` a minor release may break (REL-1.1), which
matches a set whose members still change their interfaces.

**Rejected.** `1.0.0` for the first set (it claims stability before users
have tested anything). Keeping `0.0.0` until the release (REL-1.1 asks
`develop` to carry the version of the next release).

**Consequence.** HUB-7.4. Nogat's `pyproject.toml` and the candidate's carry
`0.1.0.dev0`; the release pull request of the first set sets `0.1.0`
(REL-2.1, REL-6.6).

## ECO-077 verify-candidate runs an app on its own lock

**Decision.** `verify-candidate` runs `uv run scripts/ecosystem.py set
verify`. A member with a package runs its offline suite from its checkout in
the candidate's environment, its marker expression and coverage floor being
its own pytest and coverage settings. An app among the members (Hydrograf),
which the candidate's lock does not install (REL-6.1), runs its suite on its
own lock, whose pins of the producers `set check` holds at the set's
commits. A member whose profiles hold no `tool` (Hydrograf, Archiwista) runs
on Linux only, as its own CI does (DEV-7.7). The URL of a passing run is the
top-level `runs` of `members.toml`, from which the README is generated; `set
bump` drops it with the old commit. `set readme --check` fails when the
candidate's `pyproject.toml` installs other commits than `members.toml`.

**Why.** ECO-074 made an app a member after REL-6.5 was written, and
Hydrograf cannot share the candidate's environment: it caps `affine<3`
(its ADR-062, until pyflwdir 0.5.13) while Archiwista needs `affine>=3`.
Hydrograf and Archiwista are Linux applications until their ports, so their
suites on macOS and Windows would report the platform, not the set. The
README is generated, so the record of a run needs a place in the file it is
generated from.

**Rejected.** One lock with conflicting groups (uv `conflicts`), which would
hold two versions of `affine`, against REL-6.2. Leaving Hydrograf unverified
(it is the GUI most users reach first, ECO-074). A matrix job per member
(the members of a set change; one job per platform keeps the workflow
independent of them). A hand-edited README (the gate would call it stale).

**Consequence.** REL-6.4, REL-6.5, HUB-4.9.
`.github/workflows/verify-candidate.yml`; `release-sets/candidate-5/` holds
`pyproject.toml` and `uv.lock`.

## ECO-078 Formulas are declared once, checked at their limits and verified

**Amended by ECO-106 (2026-12-06):** a tool on Szkarpawa takes
`nogat_formulas.py` and the schema of the cards through Szkarpawa
(CMP-8.1).

**Decision.** A project that computes (`computes: true`) declares each Tier A
formula once, in code, by a `FormulaSpec` of Nogat's reference module
`nogat_formulas.py`, copied byte for byte; the spec drives the run-time checks,
the generated range, type and property tests, and the generated cards and
`docs/FORMULAS.md`. Physically impossible input and a failed precondition are
refused with `validation_error`; input outside the applicability range gives
the result with the notice `outside_applicability`; a formula never returns a
non-finite or impossible value. Evidence is at least two of reference cases,
oracles and properties; R and other external tools are frozen oracles stored as
data; tables are transcribed twice; mutation testing gates releases for
Tier A. A gross defect (CMP-9.1) is released at once (CMP-9.2).

**Why.** Decided on 2026-11-18: correctness of the formulas is the
ecosystem's foundation and academics will audit them; tests must cover
typical, extreme, boundary and out-of-range inputs, declared types, numerical
traps and impossible values. The choices are an error for impossible input
and a warning outside applicability, every project that computes as the
scope, the definition of a gross defect, and open sources first. The design
also takes one declaration instead of a card beside the code (a range
written twice will differ), tiers (auditors' time goes to Tier A),
preconditions as a third class, generated tests (a hundred formulas times
every input and kind of value cannot be written by hand consistently),
frozen oracles (R in CI is fragile and hides versions), double
transcription of tables (the riskiest artefacts), `formula_version` on
stored results (a defect's results must be found), and verification kept
apart from validation.

**Rejected.** Hand-written TOML cards reconciled with the code by a test
(checks only what it enumerates). A card per unit conversion (one units table
instead). Running R in the tests. Withdrawing an `unreferenced` formula from
the public interface (an `info` notice instead: Hydrolog's users rely on
formulas that no open worked example covers yet). Propagating the
uncertainty of empirical formulas and tables of sensitivity (research, not
verification). A wrong equation or constant only in a document, with correct
code, as a gross defect (it misleads no result; a wrong unit or range stays
gross).

**Consequence.** CMP §1 to CMP §9, HUB-2.1 (`computes`).

## ECO-079 An operator's instance: its name and logo beside the mark, its own regulamin

**Decision.** An instance of a GUI that an operator other than the author
runs on its own infrastructure may show the operator's logo and name in the
top bar beside the project's mark; the project's mark stays as the favicon
and first in the top bar and is never replaced, and the logo is a file of
the deployment served from the GUI's own origin (DEV-15.3). Such an instance
serves the operator's own regulamin in place of regulamin 1.0, which names
the author as a private, non-commercial operator and stays for the author's
instances with the statement of DEV-15.8 (DEV-15.7). The kit carries a
draft for operators, `nogat-terms-operator.md`, in the Markdown and with the
fields and data-source blocks of regulamin 1.0, so a GUI builds and fills
it the same way: the operator is the service provider and the controller of
personal data; the software is provided as is under its licence, without
warranty or liability for availability, data or results; keeping the data
providers' terms (DEV §20) is the operator's; the author's part ends with
the deployment; the operator handles contact and complaints. The draft is a
template, not legal advice, and says so; a lawyer of the author's choice
reviews it before an operator gets it.

**Why.** Decided on 2026-11-21: a client runs Obserwator on his own
infrastructure with his name and logo; the payment is only for the
deployment, operating the instance is the client's, and so is the
regulamin, for which the author prepares only a draft that protects his
interests. The project's mark names the software and keeps the family of
tools recognisable (ECO-055); the operator's name tells a visitor who runs
the service. A logo from the GUI's own origin needs no new origin in the
CSP and keeps DEV-15.7's rule that a GUI loads nothing but maps from other
servers. Regulamin 1.0 does not invoke the act on electronic services,
since its operator acts outside any gainful activity (ECO-062); an operator
in business is a service provider under that act, so the draft adds the
technical requirements, the conclusion of the contract and complaints.

**Rejected.** The operator's logo in place of the project's mark or as the
favicon (the instance would pass for another product). A logo loaded from
the operator's server (a remote resource and a new CSP origin). Regulamin
1.0 filled with the operator's values (its § 2, § 3 and § 8 would state what
is false for him). A regulamin the author writes and keeps for each client
(the author does not operate the instance and gives no legal advice). A new
kit version for the added draft (only the author changes it, REL-1.4).

**Consequence.** DEV-15.3, DEV-15.7 and DEV-15.8 are amended. The kit adds
`nogat-terms-operator.md` with its hash; its version stays `1.0.0` until the
author decides (REL-1.4). Obserwator implements both for `v3.1.0`; another
GUI adopts them when an operator needs it (DEV-17.5).

## ECO-080 The sources strip folds to one line on a phone

**Decision.** On a screen up to 860 px wide, the kit's phone, the strip of
`<nogat-sources>` takes one line (DEV-20.5): its on-screen lines start on it
in the order of DEV-20.4 and are cut with an ellipsis where they no longer
fit, then come the button „więcej” and „Źródła i warunki”. „więcej” shows
only while the line cuts them; it unfolds the strip in place, wrapped as on
a wider screen, and then reads „zwiń”. A wider screen is unchanged. The
element keeps the state as its attribute `expanded` and marks a cut line
with `clipped`.

**Why.** Decided on 2026-11-21: Obserwator's view „Stacje” on an iPhone 13
(390 × 844 px) gave the wrapped strip 127 px, five lines over the map.
Folded, the lines still begin on the product and one tap shows them whole
where they stand, so the IMGW-PIB and PMAXTP sentences are never only in the
dialog, which ECO-064 rejected. The remaining risk: § 5 ust. 3 and 4 of the
IMGW-PIB terms and ust. 1 and 2 of the PMAXTP terms want their sentences on
the product, and the folded line shows their beginning only.

**Rejected.** The strip as „Źródła i warunki” alone on a phone (the
sentences behind the dialog, as ECO-064 rejected). The lines kept wrapped
and the strip moved below the view's content. A fold wider than a phone (a
desktop strip takes at most three lines, ECO-064).

**Consequence.** DEV-20.5 is amended. The kit's `nogat-sources.js` and
`nogat-sources.css` change with their hashes; its version stays `1.0.0`
(REL-1.4, ECO-072). Obserwator and Hydrolog copy them for `v3.1.0` and
`v0.9.0`, Hydrograf and Archiwista with their next change.

## ECO-081 The kit becomes 1.1.0 with Nogat 0.2.0

**Decision.** The GUI kit's version becomes `1.1.0` in
`design/kit/nogat-kit.json`, confirmed by Nogat's `v0.2.0` on `main`
(REL-1.4). Every GUI of the round copies the manifest with the kit's files.

**Why.** Decided on 2026-11-21. Kit `1.0.0` was released with Nogat
`v0.1.0` and `v0.1.1`; since then the kit gained a file, the draft regulamin
for operators (ECO-079), and a behaviour, the strip folded on a phone
(ECO-080), with no file removed and no attribute or event of an element
changed, so the change is minor.

**Rejected.** Keeping `1.0.0` (a released number would name two different
sets of files).

**Consequence.** ECO-072's rule stands: the version moves only with the
author's consent and copies are compared by their hashes (DEV-15.6); the
manifest's own hash changes, so `drift` names every GUI copy until it is
refreshed. Obserwator, Hydrolog, Hydrograf and Archiwista copy it for the
round's releases. The regulamin stays 1.0.

## ECO-082 Providers named by their national acronyms; two attribution columns in a CSV

**Decision.** An identifier naming a data provider uses its national
acronym without diacritics and without its legal suffix (DEV-2.5): ČHMÚ is
`CHMU` / `chmu` where the code said the English `CHMI` / `chmi`, in
Obserwator's provider id, dataset keys `cz.chmu.*`, slugs `chmu_*` and the
store directories named by them, in Nogat's registry ids `chmu` and
`chmu-json/1` and in the regulamin's block `chmu`; IMGW-PIB is `IMGW` /
`imgw` where the code said `IMGW-PIB` / `imgw-pib` (Obserwator's provider
id, Nogat's registry id, file names), its `pl.imgw.*` keys unchanged (the
shortening of IMGW-PIB to IMGW was decided later on 2026-11-21); every
slug and store directory of one provider starts with its acronym, so
IMGW-PIB's `hydro_daily` becomes `imgw_hydro_daily` and its catalog moves
from `stations/versions` to `stations/versions/imgw_stations` beside
`chmu_stations` (the catalog of series follows the same rule). Text for
people keeps „IMGW-PIB” and „ČHMÚ”, and the provider's addresses
(`opendata.chmi.cz`) stay. A CSV's attribution columns are `attribution`
and `terms_notice` only (DEV-20.5): `attribution_source` and
`attribution_processed` go. No old name is accepted as input beside the new
one; files a tool stored under an old name are read under the new one, so
they need no download again. Every schema and format stays `/1`.

**Why.** Decided on 2026-11-21: the code mixed the Polish acronym of
IMGW-PIB with the English one of ČHMÚ. The two dropped columns repeated the
first two cells of `attribution` (the stations export of 2026-11-21: S and
P for IMGW-PIB, C and CP for ČHMÚ). The ecosystem is still in development,
so the change is minor and keeps `/1`.

**Rejected.** The English acronyms for both providers (IMGW-PIB has none in
use). Aliases for the old names (a second way, ECO-056). The two columns kept
beside `attribution` (the same lines twice). A new major version of the
formats (the ecosystem is still in development).

**Consequence.** DEV-2.5 is new; DEV-20.5 and DEV-20.6 are amended, and with
them ECO-060. The kit's `nogat-terms.md`, `nogat-terms-operator.md` and
`nogat-terms.html` change with their hashes; its version stays `1.1.0`
(ECO-081). A GUI that lists the block `chmi` is refused until it lists
`chmu`. Obserwator, Hydrolog, Archiwista and Hydrograf follow in their own
branches; Hydrolog still reads the two old columns in files written before,
as lines, not data. Dated records keep the old names.

## ECO-083 One pattern for the files a tool names for a user

**Decision.** A file whose name a project chooses for a user (a GUI's
download, a REST attachment, a file a command writes into `output_dir` under
a name it picks) is named `<tool>_<content>_<qualifiers>.<extension>`
(DEV-19.21): the registry name first, the content in English words joined by
`-`, the qualifiers after `_` with identifiers unchanged, ISO dates and a
person's text reduced to lower-case ASCII with `-`, only ASCII letters,
digits, `.`, `-` and `_`. The kit's statistics file becomes
`<project>_stats_<first>_<last>.csv` (`nogat` when the element names no
project, as the shell does) and its hand-off file
`<producer>_handoff_<subject>.json`, the producer being the envelope's
`producer.tool`, which the schema requires; `nogat-handoff.js` exports the
reduction of a person's text as `nameSlug`.

**Why.** Decided on 2026-11-21 for the whole ecosystem in one round, after
Obserwator's station list: each tool named its files its own way, with
Polish and English words, `-` and `_`, the tool's name and the station's
code each in a different place, and a downloads folder did not tell which
tool wrote a file. The hand-off loses `.handoff.json`: no reader needs the
suffix, since the kit's `readFile` reads any picked file and Hydrolog's
pickers accept `.json,application/json`, and the content word `handoff`
marks the file as the suffix did, so a second pattern for one kind of file
is not kept. The subject, a person's text, was kept with spaces and
diacritics, which the rule leaves out of names.

**Rejected.** Polish content words (the code, the schemas and the
identifiers are English, DEV-2.1). Names without the tool's name (a
downloads folder would not tell which tool wrote a file).
`<subject>.handoff.json` kept as an exception (a reader would need it, none
does). The tool's name last. `-` between the parts (content words, dates
and a person's text hold `-`, so the parts could not be told apart).

**Consequence.** DEV-19.21 is new and DEV-15.5 is amended. The kit's
`nogat-admin.js` and `nogat-handoff.js` change with their hashes; its
version stays `1.1.0` (ECO-081). Obserwator, Hydrolog, Hydrograf and
Archiwista rename their downloads, attachments and default output names in
their own branches and copy the kit, with their manuals and labels that
name `….handoff.json`; Kartograf keeps the names of plain mode
(DEV-19.5). No old name is kept beside a new one.

## ECO-084 Operational data are kept as captures of an unverified tier; serving them is the operator's decision

**Amended by ECO-092 (2026-11-24):** PIG-PIB's automatic measurements
without validation (`mwp_auto`) are operational data, and the readings of
its MWP database verified ones (DEV-20.8).

**Amended by ECO-113 (2026-12-12):** in a deployment the scheduled downloads
are Archiwista's jobs on the host of the data, from a schedule in its
`config.toml`, and no timer of the computing host writes the raw root. The
captures of current data (`current poll` and the GUI's live fetches) stay in
the computing host's spool, sealed nowhere and copied daily to
`<data_dir>/backup/obserwator-spool`, until it is decided whether
Archiwista archives them, they are kept as they are, or dropped.

**Amended by ECO-120 (2026-12-23):** the captures a serving host other than the
computing host makes on a front's demand stay on that host, are copied nowhere
and may be dropped by its size cap; the computing host's spool keeps ECO-113's
rule. The night's downloads restore most such answers; the rest, one provider's
ten-minute meteorological values of the current day, is of no lasting value.

**Decision.** Every answer a provider adapter of Obserwator receives —
archive and file downloads, files an operator feeds, API answers, the GUI's
live fetches, warnings and water-state classes included — is written to the
raw root as it came, with an `obserwator-meta/1` sidecar (the time, the
address without any credential, the provider, the licence, the tier and the
publication state). Polled answers are gathered per source and UTC day into
one capture version of a dataset whose `tier` is `operational` (`telemetry`
for IMGW-PIB's monthly telemetry; `verified` for the published archives and
validated sets); a capture is an archive version of the raw root like any
other (`archive:<key>:<YYYY-MM-DD>`), not a kind of its own. Operational
tiers are stored, shown and exported only as such; in a derived series a
higher tier replaces a lower one by precedence per point, and the captured
answers stay. Per source the deployment's `nogat.toml` says `public` (shown
and downloadable in Obserwator and Archiwista) or `private` (stored; read by
the operator's CLI and library and by Archiwista's signed-in users only);
the default of a source follows its terms and is shown in `config show`. The
rate at which a source is polled is a ceiling its adapter declares; the
deployment's timers may run slower, never faster. DEV-20.8 is amended
accordingly. ECO-059 is amended in three points: Obserwator's commands run
by the deployment's user systemd timers write the raw root beside the
downloads Archiwista orders; operational data are archived as captures; the
backup copy of the raw and data roots is the deployment's `rsync` timer,
documented by Obserwator (DEV-18.5), not an Archiwista job. Nothing is
deleted; superseded derived versions may be pruned on an explicit command
only, by a later change.

**Why.** Decided on 2026-11-22: everything that comes in needs an archive;
whether serving a source is a business activity depends on the service (a
free one without ads or income is not), so it is the operator's decision,
not the software's; the polling rate suits the source; the schedule is a
systemd timer. hydro.imgw.pl forgets its operational data after six weeks
and IMGW-PIB publishes no sub-daily verified set, so a nightly capture is
the only continuous record up to yesterday; a client's instance runs
Obserwator and Hydrolog without Archiwista, so the schedule cannot live in
Archiwista's queue.

**Rejected.** Keeping only what a series needs (the archive keeps the whole).
A capture beside the adapter (a provider could forget it). A raw-root kind
of its own for captures (Archiwista 0.3.3 indexes archive versions already;
a new kind would break its scan). A rule in the code that forbids serving a
source (the operator's decision, not the software's). One polling rate for
every source. The schedule in Archiwista's queue (an instance without
Archiwista would lose it).

**Consequence.** DEV-20.8 and ECO-059 read as above; `obserwator-store/1`
and `obserwator-meta/1` stay `/1` (the optional sidecar fields `tier` and
`publication`, ECO-085). Obserwator records the captures, the tiers and the
GUI's spool in an ADR amending ADR-003 D4, ADR-013 D5 and ADR-015 D5;
Archiwista shows the tier and the publication state of a version and
honours `private` in its downloads in a later minor. The pruning of
superseded versions and Archiwista's pins wait for `store prune`
(`v3.5.0` at the earliest).

## ECO-085 Additions within version 1 of a released document

**Amended by ECO-135 (2026-12-24):** a renamed field reaches readers first, then
consumers, then writers (DAT-1.1); the order below is that of additions.

**Amended by ECO-101 (2026-12-02):** Archiwista's folder names change within
`archiwista-project/1`, an exception ECO-101 bounds; the rule stands for
every other change.

**Decision.** A released document, store layout or identifier grammar stays
at its `/N` when a change only adds an optional field (AGI-4.1), a new value
of an existing field, or a new form of an identifier (a slot, a directory
name, a time unit), provided that a reader of `/N` that does not know the
addition can leave that entry out without failing, and that every consumer
in the registry that distinguishes by the field is changed with the
producer, released in the same round, producers first (HUB-5.2), and
deployed on a shared store before the producer writes the addition there.
A change that alters the meaning of an existing field or value, or that an
unknowing reader cannot skip, increments `/N` with the author's consent
(REL-1.4). First uses: `time_unit` `hour` and the monthly slot
`series:<key>:<YYYY-MM>` of `obserwator-series/1` and
`obserwator-data/1` (Archiwista's adapter changed with them); the fields
`basins` and `parts` of Hydrograf's `instance.json`.

**Why.** AGI-4.1 settles fields, not values or forms, and two changes
raised the same question: the operational series and Hydrograf's large
basins. Decided on 2026-11-21: every schema stays at `/1` for now, since
the ecosystem is still in development.
Archiwista 0.3.3 shows the condition is not empty: its adapter refuses a
series of an unknown `time_unit` (`source.obserwator_series_unit`) and its
index's `CHECK (time_unit IN ('day', 'month', 'half_year'))` would reject
the row, so a new value is additive only when the consumer is changed first.

**Rejected.** A `/2` for every new value (every consumer would follow a
number for a change it can skip). Any new value as additive without the
consumer condition (the Archiwista case above).

**Consequence.** AGI-4.1 gains one sentence: „A new value of an existing
field or a new form of an identifier is additive under the conditions of
ECO-085.” A consumer that reads a shared store treats an unknown value it
cannot show as a skipped entry with a warning record, not as a failure
(Archiwista does so). When two changes claim the same ECO number, the one
merged second takes the next free number.

## ECO-086 CAMELS-PL as a source: geometry by Kartograf, the rest by Obserwator

**Amended by ECO-088 (2026-11-24):** what CAMELS-PL took from IMGW-PIB and
what is derived from it carry the terms line RD as well as S and P; the
licence is that of the release's Zenodo record, and the data description's
CC BY-NC 4.0 is disregarded.

**Amended by ECO-100 (2026-11-30):** L is the citation the data description
of the release asks for, not „Brzezińska i in.”, in full wherever a product
carries its lines, and short as LK on the strip only.

**Amended by ECO-136 (2026-12-25):** the split between Kartograf and Obserwator
and the pinned releases are the rule of every data set of the CAMELS family.

**Decision.** CAMELS-PL (Brzezińska, Marcinkowski, Dolich, Maharjan, Perz,
Piniewski, Kardel, Loritz, Wrzesiński; release 2.1.0, Zenodo record
23275336, DOI 10.5281/zenodo.23275336, 2026-10-11; concept DOI
10.5281/zenodo.20133182) is a data source of the ecosystem, `camels-pl` in
the registry, under CC BY 4.0 except its catchment time series derived from
E-OBS, which follow the ECA&D/E-OBS data policy. Decided on 2026-11-22:
its catchment boundaries are those of IMGW-PIB's gauges, the source of
truth; Kartograf fetches the geometry (the catchments and the gauges, a
product of its group `hydro`) and Obserwator reads it from Kartograf's
store, an optional dependency; all the rest is Obserwator's, under the
provider `CAMELS` with keys `pl.camels.*`; a catchment carries CAMELS-PL's
line and S and P of IMGW-PIB; the series derived from E-OBS are in the
store, the CLI and Python but off by default in a GUI and a REST API, an
operator's instance included, until the deployment turns them on; the
forcing is Hydrolog's, for later simulations; the signatures are
reference cases. Each tool knows the releases it supports, takes the
newest it knows and cites the exact one. DEV §20 gains the rows L and LP
(CAMELS-PL: the release, its DOI, CC BY 4.0), E (the acknowledgement the
E-OBS policy prescribes) and D (G2DC-PL+), and the terms line RE (the E-OBS
policy); DEV-20.7 links RE and DEV-20.12 says which data carry them; CMP-6.10
pins the reference cases of a published data set to its release; the
regulamin's template gains the blocks `camels-pl` and `e-obs`; the kit
becomes `1.2.0`.

**Why.** Decided on 2026-11-22, with the sources checked on 2026-11-23. The
record (`zenodo.org/api/records/23275336`) gives the licence `cc-by-4.0`,
names IMGW-PIB as the source of the discharge, the water levels and the
catchment boundaries, and states „Catchment-aggregated meteorological time
series derived from E-OBS are excluded from CC BY 4.0 and are subject to the
ECA&D/E-OBS Data Policy”; its data description (2.1.0) asks that the exact
version be cited and lists under „1 License” both CC BY 4.0 and CC BY-NC 4.0
without saying what each covers, so the record's licence and exclusion are
taken. The ECA&D/E-OBS data policy (`www.ecad.eu`, updated 2019-09-16; the
same terms as the Climate Data Store's „E-OBS product licence (rev. 1)”)
allows the data „strictly for use in non-commercial research and education
projects only” (1 b) and prescribes the acknowledgement quoted as E; it is
not CC BY-NC. G2DC-PL+ (Piniewski, Szcześniak, Kardel, Berezowski;
4TU.ResearchData, DOI 10.4121/uuid:a3bed3b8-e22a-4b68-8d75-7b87109c9feb,
2020-09-02) is CC0 1.0 by its record (DataCite `cc0-1.0`, the 4TU API
„CC0”), to which its paper (ESSD 13, 1273–1288, 2021) points; within
CAMELS-PL its catchment means fall under CC BY 4.0. The record names nine
creators, so L names the first with „i in.” and links the release's DOI,
where the full citation stands (CC BY 4.0 §3(a)(2) allows a link to the
information). Release 2.1.0 corrected the Hargreaves PET of 2.0.0, so
reference cases are pinned to a release.

**Rejected.** Obserwator fetching the geometry (geodata are Kartograf's).
The concept DOI in a line (it names no release, and the authors ask for
the exact version). The record's whole citation of nine authors in every
line (the DOI links it). A line saying the E-OBS series are for
non-commercial use (no product restates terms, DEV-20.7; RE links them).
One block of the regulamin for CAMELS-PL and E-OBS (a block holds one
provider's terms, and the E-OBS series are outside CAMELS-PL's licence). A
block for G2DC-PL+ (CC0 binds nothing, and its means reach a GUI only
within CAMELS-PL). The E-OBS series served by default (their policy allows
them for non-commercial research and education only).

**Consequence.** DEV §20, DEV-20.7, DEV-20.12 and CMP-6.10 read as above,
and ECO-060 is amended. The registry gains the data source `camels-pl`,
Kartograf's product `kartograf-camels-pl`, Obserwator's provider `CAMELS`
and the planned optional edge Obserwator → Kartograf. The kit's
`nogat-terms.md`, `nogat-terms-operator.md` and `nogat-terms.html` change
with their hashes, and its version becomes `1.2.0` with `screen-lines` of
ECO-087 (REL-1.4); the regulamin stays 1.0, since a GUI that keeps neither
block fills the same page. Kartograf's next minor, Obserwator `v3.4.0`,
Archiwista's next minor and Hydrolog's reference cases follow in that
order.

## ECO-087 Provider lines in one table; a GUI declares a line the kit does not know

**Decision.** DEV §20 gives the providers' lines in one table of provider
lines, a row per line a provider requires with its data: the code of its
text and, after it, that of its processed text; the text; the processed
text, which a product adds once the data were processed; and the order.
DEV-20.4 orders a product's lines by that order, each text before its
processed text, so a new provider is a row, not a rule; the short forms of
the strip and the terms lines keep tables of their own, and every existing
line keeps its code and its wording. The line of a provider the table does
not hold, which a deployment declares for its own network (an operator's
instance), follows every line of the table, in the order the deployment
declares, its text before its processed text. The kit's `<nogat-sources>`
shows such a line, or any other line of the view's data, on the strip when
the GUI declares it: the attribute `screen-lines` (JSON) or the property
`screenLines` holds `{text, short, links}` per line; a declared line is
shown when the view's `attribution` carries its `text` byte for byte, after
the kit's own lines, in the order declared, as `short` where given, its
`links` (a word and an http or https address each) linking words of it,
else with its addresses linked; a line the kit shows itself is not shown
twice, and without the attribute every rendering stays as it was (DEV-20.5).

**Why.** Offices, municipal companies and universities join as
hydro-meteorological providers, and a rule each would grow DEV §20 by a
rule per provider; decided on 2026-11-23, Nogat's `develop` takes the
producer steps the other projects need, so the table comes first.
Obserwator's provider fed by files (`v3.3.0`) declares its line in a
provider file beside `nogat.toml`, but the kit showed on the strip only
the lines it knows (S, P, PS, PP and the short forms), so that line would
reach only the dialog; the kit's order of the strip stays on an
operator's instance, and Obserwator marks the featured provider on its map
instead (decided on 2026-11-21). A declaration by the GUI keeps every
operator's text out of the kit and keeps that order.

**Rejected.** A rule per provider (DEV §20 would grow with each). An
operator's line before G, SG and Z, or first on the strip (its place would
move as the table grows, and the kit's order stays). Child elements of
`<nogat-sources>` (the element redraws its children from its attributes).
The kit holding the lines of operators (its code would name a client). A
short form a GUI invents for a line of the table (only the table's short
forms shorten its lines).

**Consequence.** DEV §20, DEV-20.4 and DEV-20.5 read as above; every code
and every line stays, so no product changes. The kit's `nogat-sources.js`
changes with its hash, within kit `1.2.0` (ECO-086). Obserwator declares
the line of its provider fed by files for `v3.3.0`; Gdańskie Wody gets its
row once its terms give the wording.

## ECO-088 CAMELS-PL's data from IMGW-PIB carry RD; its licence is its Zenodo record's

**Clarified (2026-12-23):** CC BY 4.0 covers what the depositors may license.
Free, non-earning use is allowed on every reading; a paid service or work uses
what CAMELS-PL took from IMGW-PIB only with IMGW-PIB's written answer
(DEV-20.12).

**Decision.** What CAMELS-PL took from IMGW-PIB (discharge, water levels,
catchment boundaries) and what is derived from it carry, besides L (and
LP), S and P, the terms line RD „Regulamin danych IMGW-PIB:
https://danepubliczne.imgw.pl/regulations”, worded and placed as DEV-20.7
says: after the attribution lines, in the order of the terms lines, in
`terms_notice` of a JSON document. The rest of CAMELS-PL's data take no
terms line, except RE on what is derived from E-OBS. CAMELS-PL's licence
is that of the Zenodo record of its release, for 2.1.0 CC BY 4.0 with the
catchment series derived from E-OBS excluded and under the ECA&D/E-OBS
data policy; the data description's listing of CC BY-NC 4.0 under „1
License” is disregarded.

**Why.** Decided on 2026-11-24, on the points left open after the first
changes for CAMELS-PL: RD on these data, and the licence taken as the
Zenodo record gives it for 2.1.0. DEV-20.7 required RD on every product
with IMGW-PIB data yet said that CAMELS-PL's data take no terms line, and
DEV-20.12 gave CAMELS-PL's IMGW-PIB data S and P only. CAMELS-PL's CC BY
4.0 cannot lift the terms under which IMGW-PIB publishes the data it took,
and the same series Obserwator holds straight from IMGW-PIB carry RD, so a
gauge's data would otherwise carry other lines by the route they came.
ECO-086 took the record's licence already; this entry confirms it, and the
data description's CC BY-NC 4.0, which does not say what it covers, binds
no product.

**Rejected.** S and P alone on CAMELS-PL's IMGW-PIB data (IMGW-PIB's terms
bind them whoever redistributes them). The data description's CC BY-NC 4.0
for any part of CAMELS-PL (the record names CC BY 4.0 and only the E-OBS
exclusion, and the record is taken).

**Consequence.** DEV-20.7 and DEV-20.12 read as above, and ECO-060 and
ECO-086 are amended. No line of DEV §20 changes, so the kit stays `1.2.0`
and the regulamin 1.0: a GUI with CAMELS-PL's IMGW-PIB data keeps the block
`imgw`, which links RD, beside `camels-pl`. The registry's
`kartograf-camels-pl` names RD. Kartograf adds RD to its CAMELS-PL sidecar
and to the `ATTRIBUTION.txt` of a plain write on its branch
`fix/camels-terms-line`; Obserwator and Archiwista carry RD on these data
from the start.

## ECO-089 One set of base maps in the kit, shared by every GUI

**Decision.** Every GUI with a map takes its base maps from the kit: the
catalogue `nogat-basemaps.json`, library-neutral data a GUI's server reads
for its setting, its CSP and its regulamin's blocks, holds Hydrograf's
three, in its order and with its labels: „OpenFreeMap szary” (`openfreemap`,
OpenFreeMap's TileJSON drawn in the kit's grey style, the default),
„OSM GUGiK szary (tylko Polska)” (`gugik-osm`) and „Ortofotomapa GUGiK”
(`gugik-ortho`), both bounded by Poland's box and never the default, with
„bez podkładu” the switcher's last choice; no entry needs a key, none is
Esri's and there is no topographic map. The kit's `nogat-basemaps.js` and
`nogat-basemaps.css` draw an entry through the GUI's own library, passed in,
with two adapters, `maplibreBasemap` for MapLibre GL JS and `leafletBasemap`
for Leaflet (a vector entry through maplibre-gl-leaflet), which check a
TileJSON's tiles to stay on the entry's origin before any tile is asked and
call `onFailure` when it or the first tiles fail, the map staying usable and
nothing switching by itself; the switcher `<nogat-basemaps>` is Hydrograf's
radio list and keeps the person's choice in the browser (`nogat-basemap`,
no server, no cookie), opening on it while it is allowed, else on the
default. Each base map's credit is the catalogue's, in Polish, in the map's
own attribution at 12 px and never in `<nogat-sources>`; up to 860 px it
folds behind „i” at the first drag. A deployment allows entries with
`basemaps`, serves one from its own copy with `basemap_mirrors` and adds
base maps of its own, each with its credit and its exact origin in the CSP,
with `basemap_extra` (DEV-18.1); no visitor adds one in the browser. No
`img-src` or `connect-src` holds a scheme source. The rule is DEV-15.15;
DEV-15.13, DEV-18.1 and DEV-20.9 are amended.

**Why.** Decided on 2026-11-24 for Kartograf's GUI: the base maps are
shared between the projects, with Hydrograf's as the model. Three GUIs with
a map had three sets, three switchers and three places of the credit. Two
adapters make the base maps one set in every GUI's next minor without first
rewriting Hydrograf's map; the kit's grey style writes Polish names and
follows both themes, where OpenFreeMap's Positron writes English ones; the
choice is remembered across reloads; GUGiK's services are often unstable,
so they never open by default. The catalogue is the shared default set,
which a deployment's own base maps extend without changing it, and a CSP
that names each origin keeps a script injected into the page from sending
what the page holds to any server.

**Rejected.** One written list kept in each GUI by hand (it drifted
already). MapLibre in every GUI before the base maps are shared (Hydrograf's
move to MapLibre is a change of its own, after which the Leaflet adapter is
retired). OpenFreeMap's own Positron style. The providers' English credits.
A choice the browser forgets at a reload. GUGiK's topographic map. A base
map a visitor adds in the browser, whose `connect-src https:` would let an
injected script send data to any HTTPS server (dropped on 2026-11-24). A
REL-1.1 deviation for Obserwator's two settings, which `v3.5.0` deprecates
and translates at start instead.

**Consequence.** The kit becomes `1.3.0` (REL-1.4): a kit change takes the
version `develop` carries while no member is released with a copy of it,
else the next minor, and the members of Nogat `v0.3.0`'s round carry copies
of `1.2.0`. The regulamin becomes 1.1, its § 8 ust. 7 naming the base map
among the settings the browser keeps, as decided on 2026-11-24 (its blocks
`osm` and `gugik` already name the catalogue's providers, so no block
changes); the operator's draft takes the same words. Obserwator (`v3.5.0`),
Archiwista and Hydrograf (their next minors) and Kartograf (its first map)
move to the kit one by one; until it moves, a GUI that shows other base
maps records the gap as a deviation in its `CLAUDE.md` (DEV-1.2), and a new
base map or switcher feature goes into the kit first.

## ECO-090 One chart module in the kit: zoom, pan and reset alike in every GUI

**Amended by ECO-099 (2026-11-29):** without `readout.series` the readout
steps over the x values of every series it reads, not of the first line
alone, and a zoom in stops at four of them in the range; the kit becomes
`1.4.0`.

**Decision.** Every GUI draws its charts over axes with the kit's chart
module, `nogat-chart.js` and `nogat-chart.css`, built from Obserwator's SVG
engine (its `src/charts/` at `b5a1c1a`) with Hydrolog's short time axis in
minutes and its PNG footer of the providers' lines: one plain ES module
that imports nothing, its words in Polish in `CHART_TEXTS` and a GUI's
other language through `spec.texts`, its numbers and dates in the language
of `spec.locale` (`pl-PL` by default) and in a GUI's own date format
through `spec.dateFormat` (Archiwista's `RRRR.MM.DD`), every token with its
light fallback and every class under `.nogat-chart`. It gains what
Archiwista and Hydrograf need: a second unit on a right-hand axis, spans
over gaps, hollow and diamond points, an x axis without labels,
`onReadout`, `onRange` and `plotWidth()`. A chart whose x is a date, a time
or a value zooms, never a probability axis, a band y or a chart its GUI
sets `zoom: false` (a year's months or days): a drag over the plot selects
x, at least 6 units of the viewBox, else it is a click, and a rectangle on
a chart of points (`zoom: "xy"`: the rating curve, PMAXTP), whose y is then
the person's; Ctrl with the wheel zooms around the cursor, 1.25 a notch and
a trackpad's pinch in proportion, while the wheel alone scrolls the page;
Shift with a drag, or a drag with the middle button, pans within the whole;
a double click, `0` and „Cały zakres” show the whole; on a touch screen
(`touch-action: pan-y`) one finger scrolls the page or reads the values and
two pinch and pan; `+`, `−` and the arrows past the range's edge do it by
keys. Every zoom in stops at four points of the readout's series, else at
a thousandth of the whole, and a burst of events draws once an animation
frame. Under a zoomable chart a lone „+” before a zoom, then „−”, „+”,
„Cały zakres” and the range shown, one line at 390 px with buttons of at
least 24 px; the y axis fits the values shown, and up to 860 px a zoomable
chart is drawn at its container's width. A range outlives a redraw of the
same data, and `toPng` writes the chart as shown with the providers' lines
under it. The rule is DEV-15.16.

**Why.** On 2026-11-23 charts in the apps had no zoom, pan or reset of the
view, and on 2026-11-24 it was decided that the projects' behaviour and
technology are unified. Four implementations had three sets of gestures
and three words for the reset; two copies of one engine drifted apart
(Hydrolog's), Archiwista's plain wheel took the page's scroll and Hydrograf
drew with a library of its own. The lone „+” lets a person who can neither
drag nor pinch zoom (WCAG 2.2 SC 2.5.1, 2.5.7); a probability axis holds
tens of annual values on fixed ticks, each read by the readout.

**Rejected.** Four implementations kept to one written gesture
specification (they drifted already: Hydrolog's copy). Chart.js with its
zoom plugin everywhere, as in Hydrograf (a canvas without the keys and the
readout the SVG engine has, and a second migration of three GUIs). The
wheel alone zooming (Archiwista's: it takes the page's scroll). No bar
before a zoom (the first zoom would need a path or two fingers). Zooming
the Gumbel plots. One date format for every GUI (a rule of its own, over
tables as well as charts).

**Consequence.** The kit becomes `1.3.0` (REL-1.4): a kit change takes the
version `develop` carries while no member is released with a copy of it,
else the next minor, and the members of Nogat `v0.3.0`'s round carry copies
of `1.2.0`. Obserwator (`v3.5.0`), Hydrolog, Archiwista and Hydrograf (off
Chart.js) move to the module one by one, each in its next minor; until it
moves, a GUI that draws its charts otherwise records the gap as a deviation
in its `CLAUDE.md` (DEV-1.2), as ECO-055 and ECO-058 did, and its chart
code takes fixes only: a new chart feature goes into the kit first
(DEV-17.5). The GUI platform's planned `chart-theme.js` gives way to the
module.

## ECO-091 Intervals beside point estimates: computed by Hydrolog, shown by Obserwator

**Decision.** The flood, precipitation and low-flow quantiles and the median
annual flow-duration curve get interval estimates, computed by Hydrolog and
shown by Obserwator (ECO-059): two-sided and central at each
`confidence_level` asked, one number in (0, 1) or a list of distinct ones,
0.95 by default; Obserwator stores 0.95 and 0.68, whose upper bound is KZGW
2017's one-sided bound at β = 84 %. A result carries the list `intervals`,
one entry per level in the order asked, named as `stats monthly`'s fields:
`confidence_level`, `ci_method` (`parametric_bootstrap`, `delta` or
`order_statistics`), `ci_lower` and `ci_upper` aligned with the quantiles or
the curve's percentages, an element `null` where undefined, and `ci_samples`,
the bootstrap samples kept of 999. An interval not computed has its method,
bounds and samples `null` and the notice `interval_not_computed` (level
`warning`) with `details.reason` `fit_method`, `too_few_values`,
`bootstrap_failures`, `nonregular_fit` or `too_few_complete_years` and
`details.confidence_levels`; a bound of a discharge or a precipitation below
0 is `null` with the reason `below_physical_range`. These are optional
fields within each document's `/1` (ECO-085). The methods: an L-moments fit
by the percentile interval of the 999 parametric bootstrap refits that
already give `ad_critical_values`; a maximum-likelihood fit by KZGW's delta
method, the bound of Pearson III and Weibull held at its estimate and the
expected information of the two other parameters in closed form, the
log-normal on ln Q, the GEV by its observed information and only where
ξ > −0.5; moments and least squares none; the median annual flow-duration
curve by order statistics of the annual curves (Vogel and Fennessey 1994).
CMP-2.3 lists an interval's side, level and method among a spec's
conventions; CMP-6.11 has its coverage simulated, reported in
`docs/FORMULAS.md` and asserted within three Monte Carlo standard errors,
3√(c(1 − c)/m), per element, its seed fixed once in the test and recorded;
the reference module gains `assert_coverage`, `assert_interval_properties`
and the coverage in `formulas_markdown`.

**Why.** Obserwator showed point estimates only; interval estimates beside
them, with both levels computed, were decided on 2026-11-24. A design value
at T of 100 to 1000 years from 30 to 60 maxima is an extrapolation, and the
regulation (Dz.U. 2026 poz. 692) and KZGW ask for its upper limit; both
levels of a fit come from one computation, so storing both adds no run. The
first wording asserted coverage within two standard errors,
2√(c(1 − c)/m); amended on 2026-11-25: a right exact interval fails that in
about 4.6 % of assertions whatever m, and Hydrolog asserts one per return
period, level, sample size and distribution, so only a seed chosen to pass
would pass; three standard errors fail one assertion in about 370.

**Rejected.** Storing 0.95 only and computing 0.68 on request (both levels
come from one computation, so storing both adds no run). A bootstrap for
every fit method (minutes per request, Hydrolog's ADR-0048). The profile
likelihood (one constrained search per return period). A nonparametric
bootstrap of the annual maxima (too narrow for 30 to 60 values, Kyselý
2008). KZGW's tables A.3 and A.4 in code. The observed information of all
three parameters of Pearson III and Weibull (not regular below a shape of
2, Smith 1985). `stats monthly`'s flat fields instead of a list (one fit
gives every level from one computation). Intervals of SSQ, SWQ and SNQ
(characteristic values of the record by IMGW-PIB's definitions) and of the
rating curve (a matter of its own). Coverage within two standard errors
(above).

**Consequence.** CMP-2.3 and CMP-6.11 read as above, in standard 1.3. The
copies of `nogat_formulas.py` in Kartograf, Obserwator, Hydrolog, Hydrograf
and Hydraulik are behind until each project's next release copies it
(CMP-8.1, `drift`). Hydrolog `0.10.0` declares the three interval specs with
their coverage tests and gives `intervals` in `stats flood-frequency`,
`stats low-flow` and `stats duration-curve`; Obserwator, in the release
that first runs Hydrolog `0.10.0` (`v3.4.0` or `v3.5.0`), stores
`[0.95, 0.68]` and shows both levels, selectable; one `analyses build`
follows both. Archiwista and Hydrograf read none of these results, so
ECO-085's condition holds; `stats monthly` keeps its fields.

## ECO-092 PIG-PIB's groundwater monitoring as a source: CC BY 4.0, its terms linked

**Decision.** PIG-PIB's Monitoring Wód Podziemnych (MWP) of the state
geological service is a data source of the ecosystem, `pig` in the
registry: the points, the groundwater readings and the spring yields of the
service `hydrogeologia/mwp` and the automatic hourly measurements of
`hydrogeologia/mwp_auto` at cbdgmapa.pgi.gov.pl. Its licence is the CC BY
4.0 of dane.gov.pl's dataset 170, which lists the service, and that
record's `license_description` „Other (Public Domain)” is disregarded, as
ECO-088 disregarded a contradictory field; PIG-PIB's terms of reuse are
linked, never restated. DEV §20 gains the row W and WP at order 8, after D,
so G, SG and Z become 9 to 11 in their order: W names PIG-PIB, the MWP of
the state geological service, the times of creation and acquisition in G's
forms and the licence with its link; WP „Dane PIG-PIB zostały przetworzone”
is fixed and never names the processing (ECO-071), whose extent the info
texts and the guide (DEV-15.14) and Obserwator's intake note and ADR state.
The strip shows W as WK „Źródło: PIG-PIB, CC BY 4.0”, „PIG-PIB” linked to
https://www.pgi.gov.pl/psh and „CC BY 4.0” to the licence, between CK and
GK; the terms line RW links PIG-PIB's terms of reuse, after RE. The rule is
DEV-20.13, and DEV-20.5, DEV-20.7 and DEV-20.8 are amended: the readings of
the MWP database are verified data, and `mwp_auto`, which PIG-PIB calls
„bez walidacji”, is operational data. Obserwator takes PIG-PIB in as the
provider `PIG` (keys `pl.pig.*`, the national acronym of ECO-082) of the
source class `other`, in `v3.3.0`.

**Why.** Decided on 2026-11-24: these data are versioned too. The service
holds one month of readings and no history of its own, so every month not
captured is lost. The sources were read on 2026-11-24: dataset 170 gives
CC BY 4.0 with no condition of its own (`license_condition_default_cc40`
true, `current_condition_descriptions` empty) and lists the service's WMS;
PIG-PIB's terms of reuse, linked as that WMS's `AccessConstraints`, ask for
the source with the times of creation and acquisition, the fact and the
extent of processing, and that recipients be told the terms' full text;
the open-data act (art. 15 ust. 1) allows conditions on no more, and
Prawo wodne (art. 386 ust. 3) gives PIG-PIB's information for reuse free
under that act. W, WP and RW carry what a line can; the extent of
processing is a formula's matter, not a line's. PIG-PIB checks the readings
before they enter the MWP database („poddawane są weryfikacji na każdym
etapie”), and its yearbook holds aggregates only, so no later verified
source replaces them; PSG is a state service but no hydro-meteorological
service of a WMO member. RW is R with the provider's letter, as RE is
E-OBS's.

**Rejected.** PIG-PIB's own terms as the governing licence (the record that
lists the service names CC BY 4.0, and the terms add nothing W, WP and RW
leave out but the extent of processing). The extent of processing in WP
(ECO-071). The tier `operational` for the MWP readings (it would label
PSG's checked database „niezweryfikowane” on every surface). The source
class `nmhs` (it is defined by WMO membership). `PGI` and `pl.pgi.*`
(ECO-082 rejected English acronyms). RG as the terms line (left for GUGiK's
conditions, which a regulamin links today).

**Consequence.** DEV §20, DEV-20.5, DEV-20.7 and DEV-20.8 read as above
with DEV-20.13, and ECO-060, ECO-064 and ECO-084 are amended. The kit's
`nogat-sources.js` knows W, WP and WK, and the regulamin's template and the
operator's draft gain the block `pig` in place, `nogat-terms.html`
regenerated: all within kit `1.3.0` and regulamin 1.1, which no member has
released yet (ECO-089, ECO-090), and a GUI that keeps no block `pig` fills
the same page. The registry gains the data source `pig`, Obserwator's
`pig` and its planned content form `pig-json/1`, and PIG-PIB in the
summaries of Obserwator's stores and Archiwista's raw root. Obserwator
takes the provider in `v3.3.0`; data received later by request carry the
request form's sentence as a line of their own, added to the table when
they enter.

**Amended by ECO-096 (2026-11-27):** PIG-PIB is of the source class
`state`, not `other`; its rejection of `nmhs` stands, since the class is no
longer defined by WMO membership. PIG-PIB's notice that its data come from
no hydro-meteorological service, the lines W, WP, WK and RW and the tiers
are unchanged.

## ECO-093 One command builder in the kit, generated from the commands-1 entry

**Decision.** The kit gains the command builder, `nogat-command-form.js`
and `nogat-command-form.css`: the custom element `<nogat-command-form>`,
the editor of producer commands planned for the GUI platform, built from
Hydrolog's catalog form (`gui/web/src/forms/model.js` and
`command-form.js` at `ffe8538`) as a plain ES module that imports nothing,
its words in Polish in `COMMAND_FORM_TEXTS`. It is generated from a
command's commands-1 entry: a field per option by its type, in the
option's section, in Polish where the catalog is, the optional options
without a default under „Opcje dodatkowe”; a choice per `one_of`; the
fields the rules show, disable and require; the path options left out with
`paths="hidden"` where the app owns the paths; the line written by the
GUI's binding of the tool's `format_command` with „Kopiuj”, a pasted line
read by its binding of `parse_command`, and a message of the tool under
the field `details.option` names. `options` is the call in the catalog's
types and `setOption` takes one value from the GUI's map. The fields it
reads become optional fields of commands-1 and of AGI-2.3, each as a
producer already declares it: an option's `items` (a type name, Kartograf's
and Hydrolog's, or a JSON Schema, Obserwator's), `exclusive_minimum` and
`exclusive_maximum` and `i18n.pl` with `description` and `enum`
(Hydrolog's), `format` (Hydrolog's and Obserwator's), `section` and the
rules `requires`, `excludes`, `applies_to` and `required_when`, the last
two `{option: true | [values]}` (Kartograf's constraints), and a command's
`one_of`, alternatives of which exactly one is given in full (Hydrolog's),
beside an option's `one_of`, a group of which at most one is given.
`nogat-server/1` (ECO-094) names Kartograf's capabilities `catalog`,
`plan` and `script`. The rule is DEV-15.17; AGI-2.3 is amended.

**Why.** Kartograf gets a GUI that writes a command or a script for the
user's own machine (decided on 2026-11-24): its form is generated from the
command catalog so that a new option of a command appears without GUI
work, and the shared part is a kit component that Archiwista's „Kreator
polecenia” takes too, as chosen for the GUI platform and kept for Latarnik
(ECO-095). Kartograf, Hydrolog and Obserwator declared the same rules three
ways (constraints of a spec, a command's `one_of`, a command's `exclusive`,
`alternatives` and `requires`) and exported most of them only in prose:
one optional form in the shared schema lets one element read every
catalog. The tool's `format_command` and `parse_command` stay the only
writer and reader of its lines (AGI-2.1).

**Rejected.** The editor in Archiwista only. Hydrolog's Preact component as
it is (the GUIs share no framework; a custom element runs in each). Each
tool's own names of its rules in the schema (three readers in one element).
A line written by the element from the options' flags (a second writer of a
tool's lines drifts from its `format_command`; a GUI without a server binds
its own code). An `i18n.pl.label` per option (the GUI's `labels` give one
where it wants a label).

**Consequence.** The kit gains two files within `1.3.0`, which no member
has released yet (ECO-089). commands-1 and AGI-2.3 grow within `/1`
(AGI-4.1, ECO-085): the catalogs of Kartograf, Hydrolog, Obserwator,
Hydraulik and Retman on `develop` validate unchanged. Kartograf exports
its sections, Polish texts and constraints in these fields and builds its
GUI on the element (in the minor after `0.9.0`); Archiwista's „Kreator
polecenia” follows in a change of its own; Hydrolog, whose form the
element comes from, moves to it in a minor of its own and records its form
as a deviation in its `CLAUDE.md` until then (DEV-1.2); a new feature of a
command form goes into the kit first. The registry gives Kartograf
`interfaces.rest`, marked planned until the release that brings `kartograf
server`, and the planned service `kartograf-server`, which Latarnik routes
at `/kartograf/v1/…`. The GUI platform's planned `command-form.js` gives
way to the element.

## ECO-094 Goniec, a QGIS plugin over the tools' servers: GPL-2.0-or-later, the profile `plugin`

**Amended by ECO-120 (2026-12-23):** Goniec connects by default to the front's
own address, its starting point and its one OGC API point; the public read-only
API, its limits and its caching are the front's, and Obserwator keeps its
caches of the providers when it serves a front (AGI-6.8).

**Decision.** Goniec is a project of the ecosystem: a QGIS plugin,
repository `Goniec`, QGIS folder `goniec`, a client of the tools' servers
that computes nothing and downloads nothing for its own use; any server's
address may be chosen, a person's own `obserwator server` on 127.0.0.1
among them. It is a shell — connections and their authentication through
QGIS's auth manager, attribution and regulamin, HTTP caching, settings, the
CSV, clipboard and HEC exports, the panel framework — and one module per
kind of server, shown only when the connected server lists it; 0.1 has
Obserwator's module: stations, current data and series, copied or saved as
the server answers them, in forms HEC-RAS and HEC-HMS take. Its licence is
GPL-2.0-or-later, stated in Goniec's first ADR as DEV-16.1 allows;
Obserwator stays MIT. DEV §1 gains the profile `plugin`: a QGIS plugin with
no PyPI package, CLI, MCP, REST interface or command catalog, uv for its
development tools only, distributed through plugins.qgis.org; DEV-5.1 gives
its code `<folder>/` at the root, HUB-2.9 exempts it from routes, and the
registry takes the profile and `distribution.qgis`, the folder. A server
says what it serves in `nogat-server/1` at `GET /api/v1/server`, on a tool's
own server and on Latarnik alike: each service's tool, version, API majors
with their bases, capabilities in the tool's own words, OGC API landing
page, GUI, instance, regulamin and lines, and Latarnik's `state`,
`release_set` and `flows` (`schemas/exchange/server-1.schema.json`).
DEV-20.5 gains the rows of a clipboard copy, the values only with the lines
beside its button, and of a desktop GIS layer, the lines in its metadata.
The kit's regulamin 1.1 and the operator's draft name the API and the
programs that use it, Goniec among them, as a way to use a service, and the
API within its limit of requests as the way for programs.

**Why.** Using Obserwator in QGIS was proposed on 2026-11-23. Decided on
2026-11-24: the plugin only connects to a server, the source of all data,
through OGC API – Features with WFS left possible, a public read-only
`/api/v1` with limits and the latest QGIS 3.x LTR and 4.x; it is named
Goniec and licensed GPL-2.0-or-later. plugins.qgis.org approves only
plugins under a licence compatible with GPLv2 or later, the QGIS project
asks it of plugins distributed elsewhere too (blog of 2016-05-29), and a
plugin runs on QGIS and PyQt, both GPL. QGIS loads a plugin from its folder
and plugins.qgis.org takes a ZIP of that folder and refuses binaries, which
leaves a plugin no `src/` layout, wheel or command catalog and no command
to route, as the hub has none. One document at one address lets a client
find each service, its API majors and capabilities whether the address is
a tool's own server or Latarnik, so a service moved behind Latarnik needs
no change of the client; written once, it serves Goniec and Latarnik
alike. A paste target such as HEC-RAS's flow table or HEC-HMS's
time-series table takes values only, so the lines cannot travel in the
clipboard and stay beside the button and in every saved file. The
regulamin asked programs not to download in bulk and named no API, which
programs such as Goniec now use.

**Rejected.** WFS first (QGIS reads OGC API – Features with paging and
CRS84; a WFS endpoint can serve the same collections later). MIT for
Goniec (plugins.qgis.org's requirement). The name „Pegaz”. A plugin as a
`tool` with an empty package (it would owe a wheel, a CLI and a catalog it
cannot have). HEC-DSS files written by the plugin (HEC's native library is
a binary plugins.qgis.org refuses; the server writes them). The lines in
the clipboard (a paste target would take them for values). A discovery
document of each project's own (two schemas for one request would drift).

**Consequence.** ECO-003, ECO-011, ECO-052 and ECO-060 are amended.
`validate` takes a plugin without routes and refuses `distribution.qgis`
outside a plugin; Nogat's AGENTS.md lists the plugin's folder among the
tools' interfaces; the lists of the ecosystem's Python distributions in
`standards/ci/` leave a plugin out. Goniec enters the registry with status
`research` and a planned runtime dependency on Obserwator over REST, which
provides the planned `obserwator-ogcapi` and `obserwator-hec`;
`nogat-server/1` is named in the dependency's note, as `nogat-handoff/1`
is. Goniec's mark and accent pair join `design/`. The regulamin's change
stays within regulamin 1.1 and kit `1.3.0`, which no member has released
yet (ECO-089). Obserwator serves the API, its caching and `series hec` in
`v3.6.0`, Goniec 0.1 follows, and its status becomes `active` then.

## ECO-095 Latarnik, the access point and GUI hub; every tool's server by one set of rules

**Amended by ECO-120 (2026-12-23):** Latarnik is the required front of a public
deployment, in a private repository; a tool serves no GUI; Latarnik serves each
GUI's host and passes its `/api/v1/` and `/ogcapi/` to the tool's server over
an authenticated link; its own address is a starting point and one OGC API
point over the tools' collections, and the hub and `/<tool>/v1/…` there wait
for its level 2; Archiwista's host is not Latarnik's.

**Decision.** Latarnik is a project of the ecosystem, profile `app`,
repository `Latarnik`, optional in every deployment: its main access point
and GUI hub. Every tool keeps its CLI, MCP, library, server and GUI and
works alone, `<tool> gui serve` one command on 127.0.0.1; Latarnik imports no
tool, reaches each tool's server over HTTP and computes nothing: it routes,
checks, limits, caches, logs and chains calls, and a step that needs logic is
a tool's command. It listens on 127.0.0.1 behind the host's one edge, which
keeps TLS; each GUI keeps its own host, which Latarnik passes whole to the
tool's server; its own host serves the hub at `/`, `nogat-server/1` of every
service at `GET /api/v1/server`, each tool's `/api/v1/…` at `/<tool>/v1/…`
(an admin path there answers `404 not_found`) and, at its level 2, its jobs
and flows at `/api/v1/jobs` and `/api/v1/flows`, a flow being a fixed list of
catalog commands whose options are literals, inputs or JSON Pointers into an
earlier answer. A deployment runs the services of one release set, and a
service of another version stays routed and is named `other_version`. Every
GUI becomes files over its tool's `/api/v1`, and every number comes from a
tool's server: Hydrolog gets `hydrolog server`, Obserwator's GUI moves from
its private API to `/api/v1`, and Hydrograf's API moves from `/api` to
`/api/v1`, its catalog, envelopes and jobs, `/api` then removed. A server
follows AGI §6: a read-only command whose inputs a URL cannot carry is a
`POST`, `server` and `jobs` are reserved groups, OpenAPI is at
`/api/v1/openapi.json`, each command's route and key are the catalog's
optional `rest` (`{method, path, key}`; a command list MAY carry `effects`,
`check` and `rest`, and commands-1 `long`), the catalog decides access and
caching (AGI-6.8), the client's address comes only from a trusted proxy's
`X-Forwarded-For` and links are relative but OGC API's (AGI-6.9), and a long
run is a job, `nogat-job/1` (`schemas/exchange/job-1.schema.json`,
AGI-6.10), whose reasons `job_running`, `run_as_job` and `other_version` of
`conflict` and `job_expired` of `not_found` the registry's meanings name.
Stage 2 of the GUI platform (ECO-058) is replaced: no GUI hosted as a module,
the entry point group `nogat.gui` retired.

**Why.** Decided on 2026-11-24: the access point and the GUI hub are one
project of their own, Latarnik; Hydrolog gets its server; Kartograf's GUI
is static over a read-only `kartograf server` that Latarnik routes. Two
GUIs computed in their own GUI servers behind private APIs (Obserwator,
Hydrolog), while Hydrograf's and Archiwista's were files over their APIs;
a 137 km² hydrograph took about 150 s behind Hydrograf's nginx, which
waits 120 s, so the GUI got a `504`; every public GUI repeated its limit,
cache and logs; a tunnel rule forwards the full path and strips no prefix.
Routing over HTTP keeps each tool alone and in its own environment, and
Hydrograf in Docker has no package to host.

**Rejected.** Stage 2's one process hosting Hydrolog's and Obserwator's GUI
modules through `nogat.gui` (Latarnik would share the tools' environment).
Caddy or nginx with a generated configuration (the catalog's access rules,
the problem documents of a `429` and the logs of DEV-12.4 would need plugins
or a second program). Stage 2's catalog bridge `/api/<tool>/<group>/<verb>`
(each tool's own `/api/v1` already is one). Flows with conditions,
arithmetic or geometry (logic is a tool's command). The PMAXTP depth at a
catchment's centroid (one point would get two design depths; Hydrograf's
catchment mean is a command of its catalog). Obserwator's `analyses build`
through `hydrolog server` (thousands of calls over hours would hold the
workers persons share). TLS, sign-in or frames in levels 1 and 2.

**Consequence.** ECO-003, ECO-058 and ECO-059 are amended; AGI-6.1, AGI-6.2,
AGI-6.5, AGI-2.2 and AGI-2.4 change and AGI-6.7 to AGI-6.10 are new, within
version 1 of commands-1 and command-list-1 (AGI-4.1). Latarnik enters the
registry with status `research`, profile `app`, `interfaces.rest`
`/api/v1`, the route `GET /api/v1/server` and planned runtime dependencies
over REST on Obserwator, Hydrolog, Hydrograf, Kartograf and Archiwista;
`nogat-server/1` is named in their notes, as `nogat-handoff/1` is. Its mark
and accent pair join `design/`, and the lists of the ecosystem's Python
distributions in `standards/ci/` name it. Each tool changes on its own,
producers first: Hydrolog's server, Obserwator on it, Hydrograf's
`/api/v1`, Kartograf's server, then Latarnik's levels 1 and 2; the
registry follows each step, Latarnik becoming `active` at the end. Its
repository is created by hand.

## ECO-096 The source classes are state services and other sources

**Decision.** The two source classes of a provider are `state`, a state
service set up by statute and run by a state body or state research
institute (IMGW-PIB, ČHMÚ and PIG-PIB, the państwowa służba geologiczna
with its hydrogeological tasks of Prawo wodne), and `other`, every other
operator (municipal companies, offices, universities, an operator's own
network; Gdańskie Wody and every provider fed by files). `nmhs` becomes
`state` in one release without an alias; the class stays a property of the
provider's adapter, outside every released document. A GUI names them
„Służby państwowe” and „Inne źródła”, with a solid outline for `state` and a
dashed one for `other`. PIG-PIB's notice that its data come from no
hydro-meteorological service, its lines and its tiers stay.

**Why.** After Obserwator `v3.3.0` was deployed, PIG-PIB's groundwater
data were found on 2026-11-27 under „Inne źródła” beside municipal
companies, although they come from a state service. PIG-PIB ran the
państwowa służba hydrogeologiczna from 2002 to 2023, and since 2024-01-01
the państwowa służba geologiczna carries on its tasks under Prawo wodne
(art. 369 ust. 2, art. 380, art. 381, art. 387), groundwater monitoring
and the MWP database among them
(https://www.pgi.gov.pl/psh/o-psh-info.html, read 2026-11-27). Of four
options, two classes, state services and other sources, were chosen.

**Rejected.** A third class beside the hydro-meteorological services and
the other sources (four buttons in the class switch, a third outline that
is unreadable at 16 px). PIG-PIB in `nmhs` (the heading „Służby
hydrologiczno-meteorologiczne” would be untrue for it). Keeping PIG-PIB in
`other`, as ECO-092 placed it. Keeping the identifier `nmhs` for the new
class (its name would contradict its members).

**Consequence.** ECO-092 is amended, and so is the earlier definition of
the class `nmhs` by WMO membership. No rule's text changes: DEV §20 names
no class. Obserwator changes in `v3.3.1`, a patch from its tag `v3.3.0`,
merged back into `develop`; no other member reads the class.

## ECO-097 Windows CI jobs are reported, not blocking; Linux is the priority platform

**Decision.** Windows is not blocking in any repository of the ecosystem, and
Linux is the priority platform. The Windows jobs of every repository's CI
(the template `standards/ci/ci.yml`, which the members copy) and of Nogat's
`verify-candidate` keep running and are reported, but a Windows failure fails
neither the workflow nor a merge, a release or a release set: the jobs carry
a job-level `continue-on-error` that is true for the experimental and the
`windows-latest` entries of the unchanged matrix, and a ruleset's required
checks are the Linux and macOS `gate` jobs (DEV-3.6). macOS stays blocking on
Python 3.12, and the jobs on the newest stable Python stay reported and not
blocking, as before. Windows support is best effort: the published set's
`uv.lock` stays universal for Linux, macOS and Windows (REL-6.1), and a
Windows failure is fixed in the member when it is worth fixing, not as a
condition of a merge or a release.

**Why.** Decided on 2026-11-28; it settles for every repository at once
the open question whether Windows is a blocking CI job in Hydrolog. The
deployed instances and the apps run on Linux (ECO-077), and one maintainer
cannot hold merges, releases and sets back on a platform the ecosystem does
not deploy on.

**Rejected.** Removing the Windows jobs from the matrix (a Windows
regression would go unseen until a user reports it). Windows blocking in some
repositories only, the open question's narrow form (two rules for one
template). A separate Windows workflow (its matrix and required checks would
drift from the template's).

**Consequence.** ECO-035 is amended; DEV-3.6, DEV-7.7, REL-6.5 and REL-7.1
change. `standards/ci/ci.yml`, its README and
`.github/workflows/verify-candidate.yml` carry the `continue-on-error` above.
Each member adopts it in its own repository by copying `standards/ci/ci.yml`
again and removing its Windows `gate` job from the required checks of its
rulesets.

## ECO-098 One protected pattern for the admin API of every version

**Decision.** A deployment protects exactly `/admin`, `/admin/*` and
`/api*/admin/*` (DEV-15.13): the third pattern covers the unprefixed admin
API `/api/admin/` and every versioned one, `/api/v1/admin/` now and
`/api/vN/admin/` later, without a rule per version. In Cloudflare Access a
`*` in the middle of a path matches any number of segments, the empty string
included (`example.com/foo*/bar` covers `foo/bar`, `food/bar` and
`food/stuff/bar`), at most one `*` stands between two slashes, and `/alpha/*`
does not cover `/alpha`, so `/admin` stays a pattern of its own
(<https://developers.cloudflare.com/cloudflare-one/access-controls/policies/app-paths/>).
The admin paths of the apps do not change.

**Why.** Hydrograf 0.7.x moved its admin API to `/api/v1/admin/`, which
DEV-15.13 allows (an app's own API prefix is kept), but a deployment's
`/api/admin/*` did not cover it: the admin API of a test instance stood
outside Cloudflare Access, behind the key alone. It was found at a
deployment on 2026-11-28, and one pattern for the admin paths of every API
version was decided the same day.

**Rejected.** One rule per version (`/api/admin/*`, `/api/v1/admin/*`, ...):
each new version would need a new rule, and a forgotten one leaves an admin
API open, as here. Protecting all of `/api/*`: the public API of every GUI
would sit behind the sign-in.

**Consequence.** ECO-067 is amended and DEV-15.13 changes; `design/README.md`
names the new pattern. A deployment's Cloudflare Access rules change from
`api/admin/*` to `api*/admin/*`.

## ECO-099 The chart's readout steps over every series; kit 1.4.0

**Decision.** Without `readout.series` the readout of the kit's chart
module steps over the x values of all the series it reads together, each
but a rug and a series with `readout: false`: the pointer, the arrows,
Home and End, the limit of a zoom in (four x values of their points with a
value in the range) and the point „+” and „−” zoom around reach the points
of every series, not of the first line alone. At an x each series shows its
point there, else its value as drawn: a line, an area or a band
interpolated between its points, a step the value of its point before,
bars the bar over x, points one within 6 units of the viewBox; beyond its
first or last point and in a gap it has no row. With `readout.series` the
readout steps over that series alone, as before. `onReadout` gains x as its
second argument; its index, which `readout.show` and `readout.index()` take
and give, stays that of the point in the data of `readout.series` or of the
one series read, and over several series is that of x among their distinct
x values, in their order along the axis. The readout's box takes its side
of the cursor again by its texts' measured width, not only by their
estimated one: right of the cursor where it fits, else left of it, never
past the chart's left edge. The kit becomes `1.4.0` (REL-1.4) with these
changes and the fix of `nogat-command-form.js` (2026-11-28), which the
members' copies of `1.3.0` lack.

**Why.** Obserwator's hourly chart draws the stored hours and the live tail
after them as two series, and its readout, like the kit's, which was built
from its engine, stepped over the first line's points only: the cursor
stopped at the last stored hour, and the tail's H and Q could not be read
(found on 2026-11-28). Every GUI copying the kit had the same limit wherever
its series cover different ranges of x. A value as drawn is what the
readout already showed for every series but the one it stepped over, so its
dot stays on the line. An index among the x values of several series is the
chart's own count, so `onReadout` gives the x a GUI can look up. Obserwator
found in its copy of the code, which the kit's shares, that the box's side,
chosen by the estimated width and kept after the texts were measured, let a
box wider than its estimate run past a narrow chart's right edge: at 330 px
a box of 307 px stood at x = 50 and ended at 357. The kit change and the
version `1.4.0` were decided on 2026-11-29 (REL-1.4), with a new release
set of Nogat.

**Rejected.** A list of series in `readout.series` (every GUI would name
its series, and a chart whose series it does not know in advance, such as
Obserwator's tiers of an hourly series, would still stop at one). Stepping
over the longest series (a tail after it stays unread). A line's value only
where it has a point (the readout would show no value between the points of
a sparser series, where its line is drawn). The index among the distinct x
values for one series too (a GUI's `data[index]`, Hydrograf's profile, would
break where its data are unsorted or hold two points at one x).

**Consequence.** ECO-090 is amended; DEV-15.16 does not change.
`nogat-chart.js`, `nogat-kit.json` (`1.4.0`, the hashes) and
`design/README.md` change. A chart that names `readout.series` keeps its
readout, and one whose series cover the same x values steps as before; one
whose series cover different ranges of x reads them all, and no readout's
box runs past a narrow chart's right edge. Hydrograf and Kartograf, which
carry copies of the kit, take `1.4.0` by copying its files again
(DEV-15.6), and `drift` names their copies until then.

## ECO-100 CAMELS-PL's line is the citation its authors ask for; LK on the strip

**Decision.** L, CAMELS-PL's line, is the citation that the data
description of the release asks for („When using the data please cite”),
after „Źródło danych: ” and before the licence and its link: „Źródło danych:
`<authors>` (`<year>`). `<title>` (Version `<version>`) [Dataset]. Zenodo.
https://doi.org/`<doi>`, licencja CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/)”, its authors, year and title
filled per release as its version and DOI are, each as that description
gives it. L stands in full wherever a product carries its lines: files and
their `ATTRIBUTION.txt`, the fields `attribution`, a GeoPackage layer's
description, the dialog behind the strip and a guide that cites the data.
Only the strip of a GUI view shows it short, as the new short form LK
„Źródło: CAMELS-PL `<version>`, CC BY 4.0”, „CAMELS-PL `<version>`” linked to
the release's DOI and „CC BY 4.0” to the licence, which a GUI declares for
the strip in the kit's `screen-lines`. When an old product is read, the L of
standards 1.2 to 1.5 („Źródło danych: CAMELS-PL `<version>` (Brzezińska i
in., `<year>`), …”) is L of the release its DOI names, so both forms merge
into the full one. LP, L's order and every other line stay.

**Why.** Decided on 2026-11-29, after L was checked against the
data description of CAMELS-PL 2.1.0, whose „2 Citation” reads „When using
the data please cite: Brzezińska, W., Marcinkowski, P., Dolich, A., Perz, A.
E., Maharjan, A., Piniewski, M., Kardel, I., Loritz, R., & Wrzesiński, D.
(2026). CAMELS-PL: hydro-meteorological time series and landscape
attributes for 869 catchments in Poland (Version 2.1.0) [Dataset]. Zenodo.
https://doi.org/10.5281/zenodo.23275336” (checked again on 2026-11-30 in
a stored copy of it). L named the exact release and its DOI and met CC
BY 4.0 §3(a)(2) through the DOI, but it was not the citation the authors
request, and a product's lines are where its reader takes the citation
from. The description lists the authors in another order than the record's
creators (Perz before Maharjan), so the fields follow the description. It
calls its DOI a placeholder until the final record; for 2.1.0 it is the
record's own DOI, so `<doi>` stays the DOI of the release's record. A line
of about 390 characters does not fit a strip of at most three lines, and
Obserwator 3.4.0 already shows L there as „CAMELS-PL 2.1.0, CC BY 4.0” with
the DOI and the licence linked, a short form the table did not hold (ECO-087
rejects a short form a GUI invents), so the table gains it in the form of
CK and WK.

**Rejected.** „Brzezińska i in., `<year>`” in L (not the citation asked for;
ECO-086 left the nine authors to the DOI's page, a choice no longer
kept). The citation after „Źródło danych: CAMELS-PL `<version>`” (the data
set and its release named twice). The full L on the strip as well (it would
push the other lines out of a strip of three lines). The record's order of
the authors (the description asks for its own). The kit's
`nogat-sources.js` recognising L and showing LK by itself (a change of the
kit and its version for a line that only a GUI with CAMELS-PL shows, which
`screen-lines` already carries, ECO-087). A regulamin block quoting L (the
regulamin names the provider, not a release).

**Consequence.** DEV §20 (the row L, its fields and the short form LK),
DEV-20.4, DEV-20.5 and DEV-20.12 read as above, and ECO-060, ECO-064 and
ECO-086 are amended; standard 1.6. The kit does not change: the
regulamin's block `camels-pl` names CAMELS-PL without a release and keeps
LP, so the kit stays `1.4.0` and the regulamin 1.1. Kartograf's CAMELS-PL
sidecar and the `ATTRIBUTION.txt` of its plain writes, and Obserwator's
lines, guide and strip declaration, take the full L and LK in their next
releases; stored versions keep their lines until rebuilt, and readers take
the old L as L. Watch: the description calls the data supplementary to
Brzezińska et al.'s manuscript („submitted”); once it is published,
whether L cites it too is to be decided.

## ECO-101 English identifiers in addresses, written names and public names; published addresses stay valid

**Decision.** What a person meets of a tool is English, beside the
identifiers DEV-2.1 already makes English (DEV-2.6): a GUI's address (the
path of a page or file it serves, its hash route and each part of it the
GUI names, a query parameter's name and value), every `id` of a guide's
page, since any id can be a fragment, and the static files under a guide;
the name of a folder or file that a tool writes or hands to a person; and
every public name with a Polish common word (a command, an MCP tool, a
route, an option, a field of a request, a result or a document, a code, a
Python module, class or function). Internal identifiers that carry the same
words change with them: module files and folders, constants, message keys,
storage keys (moved once), `data-*` values, element ids, CSS classes and
test files. A name is English and lower case, its words joined by `-` in an
address or an anchor; a folder is one word. What stays: text for people,
Polish proper names (DEV-2.4), the national registers' own unit types that
Kartograf's `--level` takes, a provider's own names (DEV-19.5), the names a
person gives, and history (changelogs, ADRs, stored contexts, logs). A
published address stays valid for good: each GUI keeps one alias table per
part of its address, beside the code that reads that part, maps an old id to
its new one and writes the new one with `history.replaceState`, without a
new history entry; an alias is never written, never offered in a link and
never removed. An old path of a page or file answers `308` to the new one
with a relative `Location`, so a mount prefix and the fragment stay. The
guide is at `guide/` in every GUI, `instrukcja/…` answering `308` to
`guide/…` (DEV-15.14), and the regulamin at `terms.html`, `regulamin.html`
answering `308` to it (DEV-15.7); `nogat-server/1`'s `terms.url` names it,
and the kit names its class `nogat-sources-terms` (kit `1.4.2`). Archiwista's
project layout takes English names within `archiwista-project/1`: `obszary/`
→ `areas/`, `eksport/` → `exports/`, the default data folder `dane/` →
`data/`, `.wersje/` → `.versions/`, `migawka.json` → `snapshot.json`, with
the manifest's `area.path` and the calls' area options under `areas/`, and
an optional member of the manifest marking a project in the new names. A
project is read under both names, written in its own, and moved only by a
command that `--check` plans; Archiwista's ADR names the command and the
marker (proposed: `project-migrate`, `layout: "en"`). Hydrolog's and
Hydrograf's `hietogram` becomes `hyetograph`, the word their code already
uses, in each name's own form (`precip hyetograph`, `hyetograph_type`,
`BetaHyetograph`).

**Two bounded exceptions.** First, to ECO-085: a renamed area path is a
change that an older reader cannot skip, so ECO-085 would increment
`archiwista-project/1`; the increment is declined, and the layout's
new names stay at `/1`. The exception holds only while the consumers read
the new names first (Hydrograf 0.8.1 before a project in the new names
reaches it, and every Archiwista that reads a project folder at 0.5.1
before a project there is migrated), no older Archiwista runs against a
migrated project (a rollback restores the project files first), and the
marker tells the layouts apart. It covers these five names of Archiwista's
layout and the paths that name them, nothing else. Second, to principle 12
(„leave no shim behind”): a public name renamed in a patch keeps its old
name as a deprecated alias through the patch line only (Hydrolog 0.11.x,
Hydrograf 0.8.x). The old command, MCP tool or route answers as the new one
with the notice `{"level": "warning", "code": "deprecated"}`, naming the
replacement and the minor that removes it, and `commands list`, MCP's tool
list and OpenAPI show only the new name; an old option, keyword or field is
accepted, and given beside the new one both must agree; an output field
that another member reads carries both names, any other the new one only;
an old Python name resolves to the new object with a `DeprecationWarning`.
The exception expires with each member's next minor of the `v0.8.0` round
(Hydrolog 0.12.0, Hydrograf 0.9.0), which removes the aliases. The aliases
of addresses are no exception: a published link has no expiry.

**Why.** Decided on 2026-12-02: the names are unified to English,
Archiwista included, and released as patches. A review, whose findings
were checked in code, found two GUIs mixing Polish and English ids in one
address, Polish paths in all five (`instrukcja`, `regulamin.html`, which
DEV-15.7 itself asked for), a Polish project layout in Archiwista, and 30
public names of Hydrolog and Hydrograf with the Polish `hietogram`,
against DEV-2.1 and DEV-2.4. No rule named an address or a written folder,
so each project chose its own. Addresses are linked from outside
(Obserwator's in a published post), unlike the downloads ECO-083 renamed
without their old names. Decided the same day: the layout stays at `/1`,
the public names go into the patches, since their Polish words were a
plain error, and deprecated aliases until the next minor keep the patches
within SemVer.

**Rejected.** Polish everywhere (identifiers are English, DEV-2.1, and four
of the five GUIs are mostly English already). Card ids prefixed by kind
(`air-temperature`: one card type would get two names). Addresses only,
their internal names left (one card would have two names). No aliases, as
ECO-083 did for files (a published link would land on the first view
without a word), or aliases for one release (a post has no expiry). Serving
both paths of a page (two addresses for one page and two entries in the
statistics). Keeping `regulamin.html` (a written exception to the new
rule). `archiwista-project/2` (the increment is declined, above), a number
such as `layout: 2` (a second version beside the schema's), or no marker
(a project without folders would give no sign of its names). Migrating a
project on its next write (it renames a person's folders unasked, and an older
Archiwista on the same share would no longer read it). Public names without
aliases in a patch, as principle 12 asks (every caller of the old names
would break in a patch, against SemVer), and aliases kept for good (a public
name is not a published link, and REL-1.1 lets a `0.y` minor break).
ECO-083's „No old name is kept beside a new one” applied to addresses.

**Consequence.** DEV-2.6; DEV-15.7 serves the terms at `terms.html` and
DEV-15.14 names the guide at `guide/`; ECO-061 and ECO-085 are amended;
standard 1.7. Kit `1.4.2` (the class `nogat-sources-terms` and three
comments, no change of behaviour) and the examples of `nogat-server/1` name
`terms.html`; the registry gains Hydrograf's edge to Archiwista over
`archiwista-project/1`. The members rename in patches, not minors:
Kartograf 0.10.1, Obserwator 3.5.1, Hydrolog 0.11.1, Hydrograf 0.8.1 and
Archiwista 0.5.1; once they are tagged, the registry and the examples of
`nogat-handoff/1` take the released names, and Nogat `v0.7.1` publishes
standard 1.7 and kit `1.4.2`. Hydrolog 0.12.0 and Hydrograf
0.9.0 remove the deprecated aliases. After the patches a new id is English
from its first commit, and no alias table gains a key.

## ECO-102 Social preview images from one design; a GUI's tags filled from its own address

**Decision.** Every project's social preview images come from one
template in Nogat, `design/social/social-image.html`, which `uv run
scripts/ecosystem.py social` fills per project and renders with
Playwright's Chromium into `design/social/<project>/`: `og-image.png`
(1200 × 630) for a page's `og:image` and `github-social-preview.png`
(1280 × 640) for the repository's settings, each under 1 MB and never
edited by hand. The card is dark (`--bg` of the dark theme), with the
project's `--tool-<name>` accent and mark, „Nogat ecosystem” beside
Nogat's mark, contour lines and waves, the project's name and an English
tagline of at most two lines, inside a centred 1040 × 500 box that both
platforms' crops keep; Lato 2.015 is vendored unmodified in
`design/fonts/` under the OFL and inlined, so a render fetches nothing.
A public GUI's start page carries the tags of DEV-15.18, their text the
image's name and tagline in English. The GUI copies its own
`og-image.png` into its copy of Nogat's files beside its marks, and its
server fills `og:image` and `og:url` from the GUI's own address in
`[nogat.gui]` (DEV-15.4), `og:url` with the request's path and query, so
a shared deep link stays itself; without that address both are left out.
`ecosystem.py drift` compares a member's `og-image.png` with its own
project's image only. `github-social-preview.png` stays in Nogat; it is
uploaded by hand in each repository's Settings, since no API sets it.

**Why.** On 2026-12-02 no page served `og:image` and no repository had a
preview, so a link to a tool on LinkedIn or GitHub showed a bare address.
LinkedIn asks for `og:title`, `og:image`, `og:description` and `og:url`,
an image of at least 1200 × 627, and a page and image that a crawler
reaches without a login; GitHub takes an image under 1 MB, 1280 × 640 for
best display, set only by hand. The design, the taglines, the English
text, Nogat as the only home of the GitHub images and the patches of
`v0.7.1` were decided the same day. Archiwista stays behind Cloudflare
Access (ECO-062), so Archiwista's repository card is the one to share,
and Archiwista's favicon becomes its kit mark in `0.5.1`, as DEV-15.3
asks.

**Rejected.** A hand-made image per project (eight files drifting apart,
fonts that depend on the machine). A light card (the marks' dark frame
would sit on white as a black tile). The images in the kit's
`nogat-kit.json` (it holds the modules every GUI copies whole; an image
is per project, as a mark is). A copy of `github-social-preview.png` in
every repository (no code reads it, and it drifts from the upload).
`og:image` from the request's `Host` (a local server answers
`127.0.0.1`, and a header the client sends is no address to publish), an
address written into the HTML (wrong for any other deployment, ECO-079),
a relative `og:image` (the protocol and LinkedIn take an absolute URL) or
a new setting (`[nogat.gui]` holds the address already). Tags on every
page (the guide and the regulamin are not what one shares). Polish text
beside the English image. An Access bypass for Archiwista's start page and
image (it opens the start page to everyone).
Archiwista's favicon in its next minor (DEV-15.3 already asks for the kit
mark).

**Consequence.** DEV-15.18; standard 1.7. Nogat holds `design/social/`,
`design/fonts/` and `ecosystem.py social`, and `drift` reports each GUI's
copy of its image. No kit file changes: kit `1.4.2` stays. Kartograf
0.10.1, Obserwator 3.5.1, Hydrolog 0.11.1, Hydrograf 0.8.1 and Archiwista
0.5.1 serve the tags and copy their image in the patches of the English
identifiers round (ECO-101), Hydrograf and Archiwista starting a
`nogat/nogat.json` for it, and Archiwista 0.5.1 shows its kit mark as
favicon. The eight GitHub images are uploaded by hand.

## ECO-103 The base-map switcher in a map control, one legend frame in the kit; kit 1.5.0

**Decision.** A GUI's map keeps its controls in its corners (DEV-15.19):
one legend bottom-left, zoom and the base map's credit bottom-right, the
base-map switcher top-right, and the kit draws both ends. Its
`nogat-basemaps.js` gains `maplibreBasemapControl(switcher, options)`, a
MapLibre GL JS control: a 36 px button „Podkład mapy” with the layers icon,
two stacked sheets, its title naming the base map shown („Podkład mapy:
OpenFreeMap szary”), whose modal dialog beside it holds the GUI's
`<nogat-basemaps>` unchanged, its list, failure mark, memory and `change`.
Esc, a click outside and a choice close the dialog and return the focus to
the button, the arrows only move between the entries, up to 860 px the
dialog is a sheet from the bottom, and without an allowed entry there is no
button. The new `nogat-map-legend.js` and `.css` hold `<nogat-map-legend>`,
a frame and not the content: one card, 196 px wide and 280 px above 860 px
while a part asks with `data-wide`, the heading „Legenda” with a fold
button (`aria-expanded`), the fold kept in `localStorage` under the GUI's
`storage-key`, folded at the start up to 860 px, scrolling inside when
taller than the map's free height, which `maplibreLegendControl` gives it.
The GUI's parts are its child `<section data-part data-label>`, each under a
subheading, filled with the kit's rows: a swatch (fill, line or point) and
its text, a colour ramp over its ticks, a note. The legend no longer holds
„Podkłady kartograficzne”.

**Why.** Decided on 2026-12-05: the base-map switcher does not belong in
the legend but behind a button of its own with a layers icon, as in Google
Maps, and the legends of the projects, still unlike each other with
Hydrograf the furthest apart, are made alike. The four entries took about
a third of Obserwator's legend; Hydrograf drew one card per layer with no
common heading or fold, while Nogat's mockup of it draws one legend, the
look Obserwator and Archiwista have, and no decision had scheduled the
change. A frame in the kit gives every GUI one
legend while each keeps its own content, as `<nogat-admin>` takes the
app's own sections. The dialog is modal like the kit's other dialogs, so a
click outside only closes it and the focus returns to the button. The fold
is a setting of the view's layout, which § 8 ust. 7 of the regulamin
already names („układ widoków”), so the regulamin does not change.

**Rejected.** A dropdown in the legend, one line instead of the list (the
legend would still hold the switcher). A preview image of each entry in
the dialog (a static image per entry in the kit, none for a deployment's
own base map). Hydrograf's base maps kept in its layers panel. A
stylesheet and a markup contract without an element, each GUI keeping its
own fold. Every GUI in one round, Obserwator waiting for it. A popover
that is not modal (a click outside would also move the map, and the focus
would stay where it fell). The parts moved into a wrapper of the kit's (a
GUI that renders them with Preact would no longer find them where it put
them).

**Consequence.** DEV-15.19; standard 1.8. The kit becomes `1.5.0`, a minor
(REL-1.1: a new element and two map controls, nothing removed; REL-1.4):
`nogat-basemaps.js`
(`maplibreBasemapControl`, `BASEMAP_TEXTS.control` and `close`) and `.css`,
the new `nogat-map-legend.js` and `.css` (`<nogat-map-legend>`,
`LEGEND_TEXTS`, `maplibreLegendControl`) and `nogat-kit.json`;
`<nogat-basemaps>` keeps its behaviour and API. `design/README.md` names
the corners and both elements' API, and Nogat's mockup of Hydrograf and the
specimen show the control and one legend. Obserwator copies the kit in
`v3.6.0`, Archiwista and Hydrograf (`0.9.0`) in their next minors and
Kartograf with its first map; `drift` names their copies until then.

## ECO-104 Copernicus Marine's Baltic in situ data as a source: line CM, the credit of 2.4(a), records of use

**Amended by ECO-112 (2026-12-10):** Copernicus Marine's Baltic model
products, which Koga fetches, take the credit of 2.4(a) as the line OM with
their DOIs, under the same records of use (DEV-20.14).

**Decision.** The Copernicus Marine Service's in situ observations of the
Baltic Sea, the product `INSITU_BAL_PHYBGCWAV_DISCRETE_MYNRT_013_032` (DOI
10.48670/moi-00032), of which Obserwator takes the fixed platforms (sea
level, temperature, salinity, currents, waves), are a data source of the
ecosystem, `cmems` in the registry, under the Copernicus Marine Service
licence, the annex of its service commitments. DEV §20 gains the row CM at
order 9, after W, so G, SG and Z become 10 to 12: „Generated using E.U.
Copernicus Marine Service Information; https://doi.org/10.48670/moi-00032”,
the credit of the licence's 2.4(a), with no processed text, since it says
itself that the data were processed. Every product with these data or
results derived from them carries CM and never 2.4(b)'s „E.U. Copernicus
Marine Service Information; …”: a tool reads the NetCDF files, maps their
QC flags and writes its own documents, so nothing it serves is a
redistribution, which the licence defines as a product „for which neither
format nor the data have been modified”. A GUI view shows CM on its strip
in full, declared in `screen-lines` with its DOI linked, never in the
dialog only; CM has no short form and no terms line. A deployment that
serves the data keeps the records of use that 2.6 asks for: (a) the version
records of its sync, which files it took, when, and their digests, and (b)
a count per dataset and UTC day of the series, files and analyses it
served, kept with its statistics, without any address and apart from the
access log that DEV-15.10 deletes after 14 days. The regulamin's template
and the operator's draft gain the block `cmems`: CM, the duty of 2.6 for
whoever uses the data further, quoted in the licence's words („maintain
such records to document and trace use of Copernicus Marine Service
Products”), and the link to the licence. The rule is DEV-20.14; DEV-20.5
and DEV-20.7 are amended. Obserwator takes the data in as the provider
`CMEMS` (keys `xx.cmems.*`, codes `CMEMS-<platform_code>`), with its
ADR-047.

**Why.** In situ observations of the Baltic's buoys are of particular
interest, salinity and currents first, and Obserwator takes the whole
Baltic at once (decided on 2026-12-06). The licence, read on
2026-12-06, grants use, value added products, derivative works and
redistribution free of charge and for any purpose (2.1, 2.2); 2.4 asks the
credit to be „clearly visible on the home page of the Licensee's website or
at least on the page allowing to access to the products”, in form (a) for
value added products and derivative works and in form (b) for
redistribution; 2.6 asks the licensee and its customers to „maintain such
records to document and trace use of Copernicus Marine Service Products”,
available to the service on reasonable notice, and propagates the
requirement „in all descending licences”; 8.1 lets the service revise the
licence, so its text and date are kept with the store's terms. A count per
dataset and day is a statistic, not an access log, so DEV-15.10's 14 days
stay. The duty in the regulamin is the licence's own words, which the
licence asks to be passed on, not a paraphrase of its terms (ECO-065).

**Rejected.** 2.4(b)'s credit for series served as stored (every value
Obserwator serves has a new format). A short form on the strip (the line is
short, and 2.4 asks the credit visible where the data are). A terms line
linking the licence on every product (the licence asks products for the
credit alone; the regulamin links it). A log of the CMEMS files each
visitor downloads (it would keep what DEV-15.10 deletes after 14 days). The
licence linked without its duty of records (2.6 asks that the duty be
passed on, not left to be found). Waiting for Copernicus Marine's user
support on the records a public service keeps (the question is sent when
Obserwator starts taking the data in; an answer that asks more amends
(b)).

**Consequence.** DEV §20 (the row CM; G, SG and Z at 10 to 12), DEV-20.5,
DEV-20.7 and the new DEV-20.14 read as above, and ECO-060, ECO-064 and
ECO-065 are amended; standard 1.8. The regulamin's template and the
operator's draft carry the block `cmems` after `pig`, `nogat-terms.html`
regenerated, within kit `1.5.0`, as the blocks of ECO-086 and ECO-092
came: a GUI that keeps no block `cmems` fills the same page but for the
regulamin's version and its history. The regulamin becomes 1.2: 1.1 is
released (since `v0.4.0`) and its text changes, so it takes a new number
(REL-1.4), decided on 2026-12-06; kit `1.5.0`, not
released, keeps its number, and Obserwator's `v3.6.0` copies it with the
block before its release (decided on 2026-12-06). The registry gains the
data source `cmems` and `cmems` in Obserwator's sources. Obserwator
carries CM, keeps the records and copies the kit in `3.7.0` or `3.8.0`.

## ECO-105 The computation tools: Statystyk, Meteorolog and Oceanolog beside Hydrolog; Hydrogeolog reserved

**Decision.** The ecosystem's computations on series fall to a family of
computation tools, one per domain, each a project with a repository of its
own, profile `tool` with CLI, MCP, REST and Python, its own codes from
Nogat's error registry and `computes: true`: Statystyk, the general
statistics of a series (extreme-value fits and their intervals, trends,
homogeneity, stationarity, harmonics, seasonality, events over a threshold,
duration curves, daily and monthly aggregates), cut from Hydrolog's
statistics with their history; Hydrolog, hydrology, what remains, design
precipitation included; Meteorolog, the climatology of a station
(precipitation and temperature indices, SPI, spells, the hydrothermal
coefficient, snow), cut from Hydrolog's `meteo_*` modules and `meteo`
commands; and Oceanolog, the sea (TEOS-10, stratification and the
halocline, the vector statistics of currents, Major Baltic Inflows, sea
level on one datum and surges, tides, marine heatwaves), new. Dependencies
go one way: Hydrolog, Meteorolog and Oceanolog use Statystyk, which uses no
domain tool, and Meteorolog never uses Hydrolog. Statystyk names its
commands neutrally (`stats flood-frequency` becomes `frequency`;
`mann-kendall` becomes `trend` with the method as an option only if its
default keeps today's result, CMP-2.9, else it stays a command) and carries
no alias; Hydrolog's aliases are ECO-108's. Hydrolog keeps its GUI, its
statistics views on Statystyk's library. The name Hydrogeolog is reserved
for the groundwater tool (the Standardized Groundwater Index, the
recessions of heads and springs, recharge by water-table fluctuation,
barometric efficiency, the response of heads to precipitation and
evaporation), built when both hold: a record of decades (ČHMÚ's daily
groundwater history built, or PIG-PIB's archive obtained) and a need for at
least the SGI and the recessions; it is built the same way as these tools. The
registry has no row for it until then, and Obserwator gives groundwater
series Statystyk's general analyses where the record allows. The registry
gains Statystyk, Meteorolog and Oceanolog at `status: research`, with marks
and accents.

**Why.** Decided on 2026-12-06: the sea's tool is named Oceanolog, and
Hydrolog is slimmed by cutting Statystyk and Meteorolog out of it, over a
common computation layer (ECO-106). Hydrolog's `statistics`
package is its largest, about 31,500 lines; it imports only Hydrolog's
infrastructure and no hydrological package imports it, so the cut is
clean, and its modules fall into general, meteorological and hydrological
statistics. Of Obserwator's 101 analyses, 71 call general statistics, 15
meteorology and 15 hydrology. The sea needs analyses no hydrological tool
has (ECO-104). One repository per tool lets the registry, the routes,
REL-2.1 and REL-6.6 work per tool, so Meteorolog's releases never wait for
Statystyk's. Design precipitation is the input of the design hydrograph,
imported by Hydrograf and Hydraulik, while Meteorolog describes a station's
climate, not a design storm. Obserwator's groundwater records are short
(PIG-PIB's hourly heads from 2023-07, its readings kept from 2026-11): a
tool of three analyses over three years of heads would have nothing to
compare against, and a registry row needs a repository and a plan.

**Rejected.** The statistics kept in Hydrolog (it would grow with the sea
and the climate, and every user of a statistic would follow Hydrolog's
releases). One repository for every computation tool (one version and tag
line for tools released apart, REL-1.1). Design precipitation in
Meteorolog (a dependency Meteorolog → Hydrolog, against the one-way rule).
Oceanolog's analyses in Hydrolog. Aliases in Statystyk (a new tool has no
past). Hydrogeolog built now, or a registry row for it (no repository, no
plan, and no status `planned` in the registry).

**Consequence.** DEV §1 lists the three tools under `tool`; the registry
gains them at `status: research`, each routed to its `commands list`
(HUB-2.9), with its planned edges: each to Szkarpawa (ECO-106), Meteorolog
and Oceanolog to Statystyk, Hydrolog to Statystyk and, through `0.14.x`, to
Meteorolog (ECO-108), and Obserwator to all three; `design/` gives each a
mark and an accent. ECO-003 is amended. Statystyk, Meteorolog and Oceanolog
come first, then Hydrolog's move and Obserwator's, and Retman and
Latarnik route them.

## ECO-106 Szkarpawa, the framework of the computation tools: a run-time dependency in its own repository

**Amended by ECO-119 (2026-12-15):** Szkarpawa also copies the kit's API page
(AGI-6.12), which its server serves for every tool on it.

**Decision.** Hydrolog's tool framework (catalog, dispatch, envelope, error
registry, lines, notices, formula specs and versions, the computation
versions of ECO-107, CLI, REST with `nogat-server/1` and `nogat-job/1`,
MCP) becomes a library in its own repository, Szkarpawa, published as
`szkarpawa` (import `szkarpawa`), MIT, `Szkarpawa` in the registry: profile
`tool`, a library with no CLI, MCP or REST interface of its own, so no
command catalog and no routes (DEV §1, HUB-2.9), and `szkarpawa` its
`<project>`. Each computation tool declares its catalog and functions, and
Szkarpawa generates the tool's interfaces; a tool keeps its own prefix in
every name it publishes (`statystyk-result/1`, the MCP tools `statystyk_…`,
`/api/v1`), so AGI's names do not change. It is a run-time dependency, not
a copy (DEV-15.6): a git dependency pinned by tag (REL-5.1), as HUB-7.2
pins the members, until it is decided that the members publish to
PyPI, where it goes first, depending on no member; a tool pins a compatible
range and a release set one version (REL-6.6). Szkarpawa copies byte for
byte the Nogat files it uses (the agent, exchange, formula and log schemas,
`error_registry.json`, `nogat_formulas.py` and `nogat_logging.py`), and a
tool on it takes them through it, with no copy of its own; the kit, tokens,
marks and social image of a tool's GUI stay its own copies. Statystyk,
Meteorolog and Oceanolog use it from their first version and Hydrolog from
`0.13.0`, which removes its own framework and keeps `hydrolog.exceptions`,
`operations`, `nogat_formulas` and every module Hydrograf and Hydraulik
import importable under their names; Kartograf and Obserwator keep their
own frameworks until plans of their own. It is not HUB §7's installer
`nogat`, released last (REL-6.6), while Szkarpawa is released first.

**Why.** Decided on 2026-12-06. The library is never a tool of its own (no
CLI, MCP or REST, always a dependency of the computation tools), so it
takes the name of a distributary of the Vistula delta, as Nogat does. The
framework is about 25,000 lines of Hydrolog (`catalog`
16,761, `server` 4,243, `cli` 3,120, `mcp` 1,215): four tools copying it
would mean four fixes per defect, and `drift` was made for files nobody
edits, not for a framework every tool extends. REL-1.1 gives a repository
one version source and one `vX.Y.Z` tag line, and REL-6.6 releases `nogat`
last while a producer every tool depends on is released first, so the
framework cannot live in Nogat's repository. Two copies of one module in a
process are two versions of its classes: a spec made by a tool's own
`nogat_formulas.py` would not be Szkarpawa's. DEV §1's `tool` already makes
the CLI, MCP and REST optional, so a library needs no profile of its own.

**Rejected.** A copy of the framework in each tool, DEV-15.6's way (four
fixes per defect). The framework as a package in Nogat's repository
(REL-1.1, REL-6.6). PyPI now (the members are pinned by tag until it is
decided; then only the pin changes). A tool keeping copies of the
schemas, the error registry and the reference modules beside Szkarpawa's
(two versions in one process). Kartograf and Obserwator moved now (their
own plans decide; the cost may not be worth it). A profile
`library` (DEV §1's `tool` covers it).

**Consequence.** DEV-15.6 and DEV §1 read as above, HUB-2.9 exempts a
library from routes and `validate` with it, and ERR-3, AGI-4.1, CMP-8.1 and
DEV-12.9 say that a tool on Szkarpawa takes its copies through it; ECO-003,
ECO-050, ECO-052, ECO-066 and ECO-078 are amended. The registry gains
Szkarpawa at `status: research` (`https://github.com/Daldek/Szkarpawa`, the
repository not created yet), providing the library `szkarpawa`, with
planned edges from Statystyk, Meteorolog, Oceanolog and Hydrolog; the CI
templates' audit leaves out `szkarpawa`, and `design/` gives it a mark and
an accent. Szkarpawa `0.1.0`, copied from Hydrolog's `develop` `2199720`
with the field `computation_version` and the reference corpus's helpers
(ECO-107), merges and is tagged after this decision (DEV-3.3); Hydrolog
moves onto it in `0.13.0`.

## ECO-107 A computation version per command; consumers carry results by it

**Amended by ECO-134 (2026-12-24):** a refusal is not a result. A changed code,
word or `details` of an error raises no version (CMP-2.9).

**Amended by ECO-135 (2026-12-24):** a stored result is known by its command and
`computation_version`, not by the program: it stays valid when the command moves
to another tool (DAT-7.3).

**Decision.** Each command of a project that computes has
`computation_version`, an integer from 1, raised whenever its result or
error for the same input and options can change (a formula, a default,
input handling, a dependency's numerics, a new output field) and not for a
new option whose default keeps the result; a command moved to another tool
keeps it (CMP-2.9). It is published in `commands list`, `commands schema`
and every result envelope beside `formula_versions`: `commands-1` defines
the optional field and `command-list-1` and `result-1` refer to it,
additively within `/1` (AGI-4.1, ECO-085). A reference corpus guards the
raise, `tests/reference/`: per command, recorded inputs and options that
reach its branches, each with the canonical `result`, or the error's code
and `details`, stored beside its SHA-256, notices' text and the lines of
DEV §20 left out. The gate fails, naming the command, when a result differs
under an unchanged version, and a raised version re-records the command in
the same commit. What counts is the exact canonical result, with one
bounded case: a dependency update (NumPy, SciPy, `gsw`) whose only
differences are floating values within a relative 1e-12 re-records the
corpus without a raise, in a commit that names the dependency and the
largest difference, which the gate prints and nothing else decides; a
larger difference, or one in any other field, is a raise. Szkarpawa's test
helpers hold the check, so every tool on it has the same. A consumer
carries a stored result across a producer's releases while the command's
version holds: it fingerprints the result by `(program, command,
computation_version)` wherever the program publishes the version, by the
program's package version elsewhere, and keeps with each stored result the
program, its package version and the command's version (CMP-2.8); a full
rebuild is the operator's choice (`analyses build --full`), never a rule.

**Why.** Nothing needs recomputing where the code did not change, so a
rebuild can be limited to the analyses or stations a change touches
(decided on 2026-12-06). A program's version moves with any change of
any of its commands, so a consumer that keys stored results by it
recomputes everything at each release (about 5 h on production on
2026-12-06), while a `formula_version` (CMP-2.8) misses a default, input
handling and a dependency. A version is as true as its check: a digest
alone cannot show how much changed, so the result is stored beside it, and
a dependency update that would ask many raises at once is settled by a
bounded rule, not a tolerance everywhere. A program's minor says nothing a
command's version does not, and Obserwator's `analyses build --check` (its
ADR-046) shows the count before a night's build.

**Rejected.** The package version as the key (it moves with every
command). A tolerance in every comparison (it hides real changes). A digest
without the stored result (it shows that a result changed, not what or how
much). A full build by rule at a producer's minor. Notices' text and the
lines in the digest (they change with wording, not results). One version
per program or per group of commands (one change would recompute every
command of it).

**Consequence.** CMP-2.9, AGI-2.2, AGI-2.4 and AGI-4.2 read as above, and
the three schemas gain the optional field, with contract tests; every
consumer accepts unknown fields (AGI-4.1), so none breaks. Szkarpawa `0.1.0`
carries the field and the corpus helpers; Statystyk, Meteorolog and
Oceanolog follow CMP-2.9 from `0.1.0` and Hydrolog for its 63 commands from
`0.13.0`; the other projects that compute adopt it in plans of their
own, and until then their consumers carry their results by their package
versions. Obserwator's per-result fingerprint (its ADR-046, `v3.6.0`)
takes the command's version when Obserwator moves to the new tools.

## ECO-108 Hydrolog's moved commands as deprecated aliases through 0.14.x, a bounded exception to principle 12

**Decision.** Hydrolog `0.14.0`, which depends on Statystyk and
Meteorolog, keeps each command moved to them as a deprecated alias in
ECO-101's form: the old command, `hydrolog stats <old>` or `hydrolog meteo
<old>`, its MCP tool and its route answer as the new program's command with
the notice `{"level": "warning", "code": "deprecated"}`, naming the new
program, its command and `0.15.0`, which removes them, and `commands list`,
MCP's tool list and OpenAPI show the aliases no more. The exception to
principle 12 („leave no shim behind”) covers these aliases only, through
Hydrolog's `0.14.x`; `0.15.0` removes them and with them Hydrolog's
dependency on Meteorolog. Statystyk and Meteorolog carry no alias.

**Why.** Obserwator's 101 analyses (83 of `stats`, 15 of `meteo`),
Retman's phrases and the agents' routes name `hydrolog stats …` and
`hydrolog meteo …`; without aliases every caller breaks at Hydrolog
`0.14.0`. ECO-101's exception covers only the names of its own round and
expired with Hydrolog `0.12.0` (decided on 2026-12-06), so these aliases
need a bound of their own: one minor lets Obserwator, Retman, Latarnik and
the routes move.

**Rejected.** No alias (every caller breaks in a minor that only moves
code). Aliases in Statystyk (a new tool has no past). Aliases without a
named minor that removes them, or for good (principle 12; REL-1.1 lets a
`0.y` minor break).

**Consequence.** Principle 12 keeps its words, with this bounded exception
beside ECO-101's. Hydrolog `0.14.0` carries the aliases and `0.15.0`
removes them and its dependency on Meteorolog, as the registry's planned
edge says; Obserwator moves its definitions to the new programs before
`0.15.0`, and Retman's, Latarnik's and AGENTS.md's routes move too,
Hydrolog's `stats flood-frequency` among them.

**Carried out (2026-12-23):** Hydrolog `0.15.0` (tagged 2026-12-19) removed
the aliases and its dependency on Meteorolog, and the registry no longer
lists that edge; Statystyk stays a library of Hydrolog.

## ECO-109 The national services of Sweden and Finland and five registers of state borders as sources

**Decision.** SMHI (Sweden's meteorological and hydrological observations),
Syke (Finland's Hydrologiarajapinta) and FMI (Finland's meteorological
observations), each under CC BY 4.0, are data sources of the ecosystem,
`smhi`, `syke` and `fmi` in the registry, taken in by Obserwator (its
ADR-048). DEV §20 gains H and HP, Y and YP, F and FP at the orders
10 to 12, after CM, so G, SG and Z become 13 to 15, their relative order
unchanged. The national registers whose state territories Kartograf
downloads for Obserwator's border check and the map's background
(Kartograf's ADR-066) are sources too, `mml`, `maru`, `rc-lt`, `vzd` and
`gku`, with the lines MM (Maanmittauslaitos, Finland), MR (Maa- ja
Ruumiamet, Estonia, under its open-data terms, the division's validity
date in the line), RC (Registrų centras, Lithuania), VZ (Valsts zemes
dienests, Latvia) and GU (GKÚ Bratislava, Slovakia) at the orders 16 to
20, each in the G and Z form with its products and download date. None of
the new lines has a short form or a terms line: each names its licence or
terms with their link (DEV-20.7 amended).

**Why.** Decided on 2026-12-08: one Obserwator minor takes in the national
services, Sweden and Finland first, and the catalogs' border check uses
each country's official border, which Kartograf downloads. SMHI asks to be
named as the source and that a change be stated („Du ska ange SMHI som
källa och även ange om du har ändrat i licensmaterialet”), Syke the
licensor and the data set,
Maanmittauslaitos the licensor, the data set and the time of delivery,
Maa- ja Ruumiamet itself and the day the division is valid for; the
processed texts and „dane przetworzone” state the change. The lines'
texts were settled on 2026-12-08.

**Rejected.** One line per country for the services and the register
(two licensors, two data sets). Short forms now (no GUI shows these data
yet; a GUI declares the full lines in `screen-lines`, ECO-087).
EuroGeographics' EuroBoundaryMap for the borders (not a national
register).

**Consequence.** Kartograf's sidecars of the five registers take these
lines in place of their interim wording; Obserwator's attribution gains
the origins `smhi`, `syke` and `fmi` and, for packaged borders, the lines
of the registers they come from. Sweden's and Denmark's registers need
accounts not yet created, so they have no line yet; Estonia's,
Lithuania's, Latvia's and Slovakia's services follow with their own
decisions.

## ECO-110 Koga, a regional model of the Baltic Sea, is the fifteenth project, registered before its plan is approved

**Amended by ECO-111 (2026-12-10):** the engines are Hydraulik's, and Koga
is the model of a sea on them, MIT, on Szkarpawa, documented in English,
providing `koga-meta/1` instead of `koga-boundary/1`, which
`hydraulik-boundary/1` replaces.

**Decision.** Koga is a project of the ecosystem: a regional 2D barotropic
hydrodynamic model of the whole Baltic Sea in Deltares' D-Flow FM. It is the
source of boundary conditions for coastal models and the first link of the
chain that assesses the sea-side hazard of the Polish coast. It has a
repository of its own, `Daldek/Koga`. Its profile is `tool`, with
`computes: true` and `status: research`, and its accent and mark (a
Hanseatic cog) are in `design/`. Until its first release the registry gives
it no interface and no route. Its only provided document is the planned
`koga-boundary/1`, and its only edges are the planned ones to Obserwator and
Kartograf. Nothing else is decided here: the engine, the licence, the
framework, the language of its documentation and its consumers are open
questions, and the sources and lines of its model fields come with a later
decision.

**Why.** A regional model of the Baltic Sea was proposed for the ecosystem
on 2026-12-09, under the name Koga. A registry row shows the model's planned
edges in the map while its producers (Kartograf's bathymetry, Obserwator's
tide-gauge datums and telemetry) are planned. With no interface, AGENTS.md
routes no task to a tool that does not exist yet.

**Rejected.** The registry row deferred to the plan's approval (the map
would not show the model's planned edges). Interfaces and a route `koga
commands list` now (they would route agents to a repository that does not
exist). The model inside Oceanolog or Hydraulik: Oceanolog computes from
observations and runs no engine, and Hydraulik builds SFINCS models of an
area, not a sea.

**Consequence.** README.md, standards/README.md, DEV §1 and the CI
template's audit list name Koga, so members' copies of `standards/ci/ci.yml`
differ until their next copy. ECO-003 is amended.

## ECO-111 Hydraulik holds the engines and the boundary contract, Koga is the model of a sea on them, with its sources

**Decision.** The ecosystem's hydrodynamic engines are Hydraulik's: it finds
each one, writes its inputs, runs it and reads its results, for SFINCS and
SWMM today, D-Flow FM next and XBeach later. It never bundles, installs or
pulls an engine (its ADR-0003): it finds each by a setting, then `PATH`,
then a Docker image the user already has; `hydraulik engines check
[--require <command>]` names what a command still needs, and a missing
engine is `missing_dependency` with the instructions. For D-Flow FM it
carries a build recipe, a Dockerfile and a script of its own MIT code with
no binaries, which the user runs, and the pinned version the check compares.
Koga is a ready model of a sea, the Baltic first and any other water body by
configuration: a `tool` with `computes: true` at `status: research`, MIT,
on Szkarpawa, documented in English with its end-user output in Polish by
`lang` (DEV-2.1, DEV-2.2). It owns the domain, the forcing, the
calibration, the validation, the hindcast, its products and its store with
the sidecars `koga-meta/1` (DEV §19), and it runs on Hydraulik's engines
through Hydraulik's library (`hydraulik-python-api`); the dependency runs one
way, Koga → Hydraulik. Neither imports a GPL library: model files are
written with `hydrolib-core`, `meshkernel` and `xugrid` (MIT), and a GPL
library, if ever needed, comes as a separate GPL plugin package the user
installs; D-Flow FM (AGPL) runs as a separate program.

Contracts are named by role, not by the model's dimension, and Hydraulik
owns them. `hydraulik-boundary/1` holds boundary places in NetCDF CF
(points, or lines as series of points, with their CRS), quantities from a
closed vocabulary (`water_level` above a named datum with its epoch,
`discharge`, depth-averaged `u` and `v`, `salinity`, `temperature`), UTC,
provenance and the providers' lines. It specifies three kinds, `timeSeries`
(1D nodes, 2D depth-averaged points along a line), `timeSeriesProfile` (3D,
with an explicit vertical axis: z above a datum, depth below the surface or
sigma layers) and a Q(h) relation, and water level as harmonic constituents
(amplitude and phase); each is implemented when a consumer needs it,
`timeSeries` and the harmonic level first. A reader refuses a kind
it does not support with `missing_dependency` and never mixes datums without
an explicit shift. Producers keep their formats, which Hydraulik's adapters
read: Hydrolog's `hydrolog-hydrograph-csv`, Obserwator's
`obserwator-series-csv` with its catalog's datum, and Oceanolog's `tide
harmonics` and `sealevel datum`; only Koga writes `hydraulik-boundary/1`
natively. `hydraulik-waves/1` comes later with XBeach or SnapWave;
model results and initial conditions become contracts only when a consumer
across projects needs them, and meteorological fields stay CF NetCDF with
Koga's sidecars, without a schema of their own.

Koga fetches its model fields itself from three sources of the registry:
`c3s` (the Climate Data Store: ERA5, CERRA and the GTSM-ERA5 water levels),
`cmems-models` (Copernicus Marine's Baltic physics reanalysis, analysis and
forecast, and wave hindcast) and `ehype` (SMHI's E-HYPE from its CC BY 4.0
records on Zenodo, for the rivers outside Obserwator). Its bathymetry is
EMODnet's, without national depth data, a new source of Kartograf,
`emodnet`, which the registry lists with Kartograf before Kartograf fetches
it. Koga's edges, all planned, run to Hydraulik
(library and its contract), Szkarpawa (library), Obserwator (library, a
store synced for each run) and Kartograf (program). The planned
`koga-boundary/1`, never released, is withdrawn.

**Why.** Decided on 2026-12-10 and revised the same day. The engines are a
toolkit, as Kartograf, Hydrolog and Obserwator are tools, and Koga is a
model built on them, as Hydrograf is an application; one boundary contract
serves SFINCS, D-Flow FM and later XBeach child models alike, whether the
series comes from Koga or from another producer. No D-Flow FM container can
be pulled anonymously and Deltares' binaries come with a paid service
package, so the user builds the engine from its AGPL source. The terms of
the sources were read on 2026-12-10: the Climate Data Store's data are
under CC BY 4.0 since 2025-07-02 (the catalogue entries of ERA5's single
levels, CERRA's single levels and `sis-water-level-change-timeseries-cmip6`
say `CC-BY-4.0`); Copernicus Marine's Baltic models are under its service
licence, each product with its DOI; HypeWeb's licence agreement is CC BY-SA
4.0, its whole-Europe sets are paid deliveries and small sets are
downloaded from its maps, while SMHI's E-HYPE records on Zenodo, v3.1.8
(1961–2019) and FLOWS2C-EH (2000–2024, under embargo until 2026-12-31), are
under CC BY 4.0; EMODnet's Digital Bathymetry DTM 2024 is under CC BY 4.0.

**Rejected.** The engines inside Koga, as ECO-110 registered it (every
coastal model would then depend on the model of a sea). A contract per
dimension: the kind of boundary is in the document. Koga's own
`koga-boundary/1` (the dependency would run both ways once Hydraulik's
child models read it). `hydromt_sfincs` and `dfm_tools` (GPL-3.0; the
latter's file says GPL-3.0 and its metadata LGPL-3.0). National depth data
for the bathymetry (EMODnet only).

**Consequence.** ECO-110 is amended: Koga's engine, licence, framework and
documentation language are decided, and its interfaces, store and routes
still come with its first release. The registry gives Hydraulik
`hydraulik-python-api`, `hydraulik-boundary/1` and `hydraulik-waves/1`, a
planned edge to Oceanolog and the adapters' notes on its edges to Hydrolog
and Obserwator; it gains the sources `c3s`, `cmems-models`, `ehype` and
`emodnet`; DEV §1 describes Hydraulik and Koga. The lines of the new sources
are ECO-112, but EMODnet's, which comes when Kartograf adds the source. Koga
takes E-HYPE only from SMHI's CC BY 4.0 records on Zenodo, never from
HypeWeb (decided on 2026-12-10).

**Amended (2026-12-23, Hydraulik's ADR-0019, Erratum 1):** SFINCS runs only
from its GPL sources: an executable the user compiled, or an image that a
recipe built from those sources, never a ready-made binary or image. The
image is built at the first rented computation, not in advance, and one given
to others comes with the offer of the corresponding sources. Hydraulik runs
the executable only until its container execution exists.

## ECO-112 The lines of Koga's model fields: Copernicus Marine's Baltic models, the Climate Data Store and E-HYPE

**Decision.** DEV §20 gains four rows after GU, at the orders 21 to 24, no
earlier order changing:

- OM, „Generated using E.U. Copernicus Marine Service Information;
  `<dois>`”, the credit of the Copernicus Marine Service licence's 2.4(a)
  with the links of the DOIs of the Baltic Sea's model products used (the
  analysis and forecast 10.48670/moi-00010, the physics reanalysis
  10.48670/moi-00013, the wave hindcast 10.48670/moi-00014), in the
  ascending order of their DOIs;
- CS, „Contains modified Copernicus Climate Change Service information
  `<year>`. Neither the European Commission nor ECMWF is responsible for any
  use that may be made of the Copernicus information or data it contains”,
  the attribution to the Copernicus programme that the Climate Data Store
  asks for, `<year>` the year of the download;
- CD, „Źródło danych: `<citation>` (Accessed on `<accessed>`), licencja CC
  BY 4.0 (https://creativecommons.org/licenses/by/4.0/)”, one per data set,
  `<citation>` the data set's citation as its catalogue entry gives it;
- EH, „Źródło danych: `<citation>`, Sveriges meteorologiska och
  hydrologiska institut (SMHI), licencja CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/)”, one per Zenodo record
  of SMHI's E-HYPE, `<citation>` the record's (v3.1.8 of 1961–2019,
  10.5281/zenodo.10185658; FLOWS2C-EH of 2000–2024,
  10.5281/zenodo.21874531), and EP, „Dane E-HYPE zostały przetworzone”.

None has a short form or a terms line. DEV-20.14 covers OM beside CM, with
the same records of use; DEV-20.15 (the Climate Data Store) and DEV-20.16
(E-HYPE, one EH per record) are new; DEV-20.5 and DEV-20.7 name the new
codes.

**Why.** Koga's products carry the lines of its fields from its first
release, so the standard holds them first. Copernicus Marine's licence, read
on 2026-12-10, asks value added products and derivative works for
„Generated using E.U. Copernicus Marine Service Information; insert DOIs
links here”; CM names only the in situ product, so a second row leaves CM's
bytes, and the products merged by them, unchanged. Each catalogue entry of
the Climate Data Store asks, „in addition to the requirements of the
applicable license(s)”, to cite the entry and to „provide clear and visible
attribution to the Copernicus programme and attribute each data product
used”, the former as „[Generated using/Contains modified] Copernicus
Climate Change Service information [year]. Neither …”. Every product of
Koga changes the data, so „Contains modified”, the form of the store's own
example of computed results (Copernicus Knowledge Base, its use case 2 of
ERA5). The store leaves `[year]` undefined and its example gives a year
other than that of the access; the year of the download is this decision's
reading, decided with the texts of OM, CS and CD on 2026-12-11. The data
citation names the catalogue entry by its DOI, so one line per data set
serves both citations. E-HYPE comes only from SMHI's two records on Zenodo
under CC BY 4.0 (decided on 2026-12-10), never from HypeWeb, whose licence
agreement (its page „Data Quality”, read on 2026-12-10) is CC BY-SA 4.0 and
would bind every product adapted from it to the same licence (§3(b)). CC BY
4.0's §3(a)(1) asks for the creator, the licence with its link and an
indication of changes: EH names SMHI with the record's citation, from the
record's metadata as Zenodo's API gave it on 2026-12-11, and the licence,
and EP the changes; a product with data of both records carries one EH per
record, as one CD per data set. The four rows come after GU, so no
producer's order of the earlier lines moves.

**Rejected.** CM made generic with `<dois>` (its bytes would change and old
products stop merging with new ones). One OM per product (2.4(a) lists the
DOIs in one credit). „Generated using” for the Climate Data Store (under the
licence the store used until 2025-07-02, the notice of a product passed on
unmodified). The catalogue entry's own citation as a second line per data
set (it repeats the data citation's DOI). The new rows right after CM (H to
GU would move). Writing the lines with Koga's first release (the standard
holds them first, producers first). E-HYPE from HypeWeb, its maps or its
paid delivery, under CC BY-SA 4.0 (every product adapted from it would
share alike).

**Consequence.** ECO-104 is amended. Koga carries OM, CS, CD, EH and EP
from its 0.1.0 and keeps the records of use of DEV-20.14 when a deployment
of it serves Copernicus Marine's model data; a GUI that shows them declares
them in full in `screen-lines`, and the regulamin's block `cmems` gains OM
when a GUI first serves model data. EMODnet's line comes when Kartograf
adds the source, by a decision of its own.

## ECO-113 Archiwista's host is the only writer of the raw roots; the scheduled downloads are its jobs

**Amended by ECO-120 (2026-12-23):** the captures a serving host other than the
computing host makes on a front's demand stay on that host, are copied nowhere
and may be dropped by its size cap; the computing host's spool keeps ECO-113's
rule. The night's downloads restore most such answers; the rest, one provider's
ten-minute meteorological values of the current day, is of no lasting value.

**Decision.** In a deployment with Archiwista, Archiwista on the host of the
data is the only writer of every raw root: Kartograf's store and
Obserwator's raw root. Every download into them, scheduled or started by a
person, backfills included, is an Archiwista `download` job that calls the
producer's catalog command through its adapter (for Obserwator `store
sync`), with the existing claims, network limit and one writer per store.
The logic belongs to the tool, the clock to Archiwista: everything a
source's download needs (a harvest's watermark, kept in the raw root and not
in a host's `state_dir`, pacing by a duration, a source's gaps, the wait for
DNS) is part of the producer's command, so that one call with no external
state does a whole job, and every option such a call takes is in the
producer's `commands schema`, against which Archiwista checks it.
Archiwista knows only when, in which order and what to report. A schedule
is a file, `[[schedule]]` tables of Archiwista's `config.toml`, the only
place it lives: its GUI shows it, an administrator edits it there and the
GUI writes the file back. A scheduled run is a `download` job of the actor
`scheduler`, never started twice while it runs and caught up once when
missed; `after` orders the runs instead of lock files; a scheduled job that
fails runs the deployment's alert command. Obserwator and Hydrolog build on
the computing host: series, catalogs and analyses into Obserwator's data
root on its local disk, from the raw root read-only over the share, at fixed
times after each download window; the computing host then pushes the data
root's one copy to `<data_dir>/obserwator` (DEV-18.2), the backup of the
computations and Archiwista's `obserwator_data` at once. Two things are left
out. The captures of current data (`obserwator current poll` and the GUI's
live fetches) stay on the computing host, in the spool of its `state_dir`,
polled by its own timer, sealed into no raw root and copied daily to
`<data_dir>/backup/obserwator-spool` (a backup, not a store), until it is
decided whether Archiwista archives them, they are kept as they are, or
dropped. A script outside the tools (PIG-PIB's capture) keeps its timer on
the computing host and writes its own staging, not a raw root, until it is
a command. A tool used without Archiwista runs the same single commands
from its operator's timers. ECO-059 and ECO-084 are amended.

**Why.** Decided on 2026-12-12. With all raw data from the providers
managed by Archiwista, writers no longer conflict: the raw data go through
Archiwista, and Obserwator and Hydrolog build their analyses from them. The
schedule goes into Archiwista at once, and the captures of current data
keep their regular polling on the computing host for now. Two hosts
writing one raw root over a share would need a lock across hosts, and from
Linux SQLite cannot lock a file on the storage host's share (ECO-114); with
one writer per root no lock crosses hosts. The downloads ran from the
computing host's timers through a 670-line script whose state (watermarks,
gaps) lay in that host's `state_dir`, so they could move nowhere;
Archiwista already ran `store sync` as a job on a person's command. ECO-084
kept the schedule out of Archiwista because a client's instance runs
without it; with the logic in the producer's command, such an instance
times the same single calls itself.

**Rejected.** Timers on the host of the data as an intermediate step (the
schedule goes into Archiwista at once). The download logic in Archiwista (a
tool would no longer do a whole job alone). The schedule only in the GUI,
kept in Archiwista's state database (no file to read or compare), or only
in the file with a read-only GUI (every change by hand on the host of the
data). Archiwista notifying the computing host when a download ends (a
connection from the network of the data into that of the computing host);
the builds follow by time. E-mail sent by Archiwista (a new dependency and
its credentials); a command hook instead, the deployment's alert command.
The captures sealed into the raw root on the host of the data now (it is
decided later, and nothing is lost meanwhile).

**Consequence.** Producers first (REL-6.6): Obserwator first moves the
download logic into its commands (watermarks in the raw root,
`--pace-minutes`, the DNS wait, ČHMÚ's gaps, Monday's PIG-PIB tables) and
reduces its deployment script to the builds, `current poll` and the spool's
backup; Archiwista then adds the schedule, its view „Harmonogram”, the
alert hook and `doctor`'s checks, and pins Obserwator at that release; the
hosts move afterwards, together with the move of ECO-114. The registry
lists Archiwista's raw root, Obserwator's reading of it and the scheduled
downloads as planned until the hosts move. DEV-20.8 names the spool;
standard 1.9.

## ECO-114 One place for the data, one file for its paths

**Decision.** DEV-18.7: a deployment keeps every store, every project and
every backup under `[nogat] data_dir`, on the storage that holds the data,
each store under its fixed name of DEV-18.2; a store built from others
(Obserwator's data root) lives on its building host and has one copy under
`data_dir` (ECO-113). A host's `nogat.toml` is the only place that names a
data directory: units, scripts, compose files and the apps' own settings
name none, a unit passes only `NOGAT_CONFIG`, and environment variables for
paths stay for a person's one-off command, tests and containers. Every host
mounts the storage at the same absolute path. `config show` and `nogat
doctor` show each directory; `nogat doctor` reports a directory set
outside the file in a service's unit and a store outside `data_dir`, and
notes a store on a share where SQLite cannot write (from Linux, an SMB
mount without POSIX extensions). A tool installed alone needs
no file. Archiwista takes its default store from the producers' roots in
`nogat.toml` and its projects from `<data_dir>/projects`, keeping in its
`config.toml` only stores a person adds by hand, and `stores[].root` of
`archiwista-project/1` becomes optional within version 1, a reader without
it taking the host's root of that producer.

**Why.** A deployment should be as simple and clear as possible, with one
central location for all the data. No tool hard-codes a path, yet the
deployment set them in six units, two scripts, Archiwista's `config.toml`,
a project file with absolute paths and Hydrograf's compose variables, while
its `nogat.toml` named none, and the data lay in two places. One place to
back up and to look for data, one line to change when the storage moves,
and a project that survives the move.

**Rejected.** A second base, `local_dir`, on the computing host, pushed to
the host of the data as a copy (it doubles the places). Archiwista's own
table of stores, written once by its wizard (a move edits two files). A
project's absolute store path kept, relying on the same mount path alone
(every move of the storage rewrites every project). Environment variables
allowed for paths in a deployment and reported by `nogat doctor` (the
question „where is it” has two answers again).

**Consequence.** DEV-18.2 gains the table of names and DEV-19.2 takes a
store's default root from it; DEV-18.7 is new; standard 1.9. Kartograf,
Hydrolog and Koga change nothing; Archiwista's change reverses its ADR-033,
Hydrograf takes its stores from `data_dir` and its database and tiles under
`cache_dir` and `state_dir`, and `nogat doctor` gains the table, the
deviations and the note. SQLite and GeoPackage files cannot be written over
the storage host's share from Linux, whose CIFS client cannot upgrade a
shared byte-range lock to an exclusive one without SMB3 POSIX extensions
(no change follows: in this layout no host writes them over the share). A
deployment's hosts move to this layout together with the move of ECO-113.

## ECO-115 A short README for its reader with absolute links; docs/ is an Obsidian vault

**Decision.** DOC-2.1 describes the short README the projects took on
2026-12-13: the title line `# <Tool>: <one-line description>`;
`## What it is`, 2–4 sentences on what the project does now and for whom;
`## Installation`, the prerequisites in one line, then the commands to
install, check and, for an app, start; `## First use`, 3–5 steps or
commands; `## More`, links to USAGE, the in-app guide where there is one,
the CHANGELOG and the licence; and the last line `MIT licence · Author: …`,
in about 30 to 60 lines and at most 80 (DOC-1.7). README describes the
current state only, with no upgrade notes or release history and no version
but the tag in the install command, cites no ADR, plan, requirement ID or
version of the standard, and repeats no other document. The long sections of
1.9 move to USAGE, now a required file (DOC-1.1, DOC-9.4): when to use and
when not, capabilities, errors and exit codes, data and licensing,
deployment, the material for AI agents with the MCP server's client
configuration, and development. Every rule that named README as the place
of a fact (the command that reads a server's logs, GPL dependencies, a
GUI's tile limit, its counts and its checks, environment variables,
credentials, the backup of a store, the MCP SDK version) names USAGE, and
Nogat's AGENTS.md links an app's USAGE instead of its README. README links a
file of its repository by an absolute URL,
`https://github.com/Daldek/<Project>/blob/main/<path>` with its anchor
(DOC-1.4). Each repository's `docs/` is an Obsidian vault: its documents
link each other with relative Markdown links, never wikilinks, and
`.gitignore` lists `.obsidian/` (DOC-1.8).

**Why.** The projects' READMEs were rewritten to the short layout on
2026-12-13, and the standard follows them instead of the long one. A reader
on GitHub or PyPI needs what the tool is, how to install it and how to
start; the fourteen sections repeated USAGE, DECISIONS and AGENTS.md.
README lies outside the vault of `docs/`, and PyPI, which shows README as
the project's description, cannot resolve relative links; `main` holds the
released state that README describes.

**Rejected.** DOC-2.1's fourteen sections kept and the READMEs rewritten
back (the sections repeated USAGE, DECISIONS and AGENTS.md). Relative links
in README, which GitHub resolves (they break on PyPI). Links to `develop`
(README would point at documents of unreleased work). Wikilinks in `docs/`
(only Obsidian resolves them). The README summary held to 400 characters
(most of the new `## What it is` sections are longer; the layout counts
sentences).

**Consequence.** Standard 1.10, in preparation: DOC-1.1, DOC-1.4, DOC-1.7,
DOC-2.1 to DOC-2.5, DOC-9.4 and DOC-12.1 change and DOC-1.8 is new;
DEV-12.9, DEV-13.5, DEV-15.9, DEV-15.11, DEV-15.13, DEV-18.3 to DEV-18.5,
AGI-5.1 and HUB-4.3 name USAGE, REL-4.2 puts its comment after the last
line, and `standard` resolves the absolute links to Nogat's own files
(HUB-4.7). ECO-041 and ECO-052 are amended. The members' READMEs link their
files on `main` (branch `docs/readme-absolute-links` of each), and the tests
that checked README's relative links check that its absolute links reach
files of the repository; a link to a document that `main` lacks resolves
with the member's next release.

## ECO-116 Neutral repositories: working documents outside git

**Decision.** A repository holds what users and contributors of the released
project need: code and tests, the files of DOC-1.1, the CHANGELOG, the ADRs
and, in Nogat, the standard and the registry. Working documents — the
progress note (formerly `docs/PROGRESS.md`), plans (formerly `docs/plans/`),
specs, research, reports, runbooks, history notes — are kept outside git,
in the maintainer's private notes; no committed file names their location;
an agent finds them through its host's local, uncommitted configuration.
What stays in git is neutral (DOC-1.9). History is not rewritten.

**Why.** The repositories are public. The plans and the progress notes had
grown into a record of sessions, approvals and the maintainer's hosts,
addresses, accounts and deployments, which users do not need and which maps
a private network.

**Rejected.** Rewriting every repository's history (it changes every commit
and tag that release sets and lock files pin, and GitHub keeps the commits
of pull requests and forks). A private repository for the working documents
(the maintainer keeps them with his other notes). Keeping the plans and
moving only the progress notes (the plans hold the same detail).

**Consequence.** Standard 1.10: DOC-1.1, DOC-1.2, DOC-1.7, DOC-6.1,
DEV-17.3, DEV-17.4, HUB-5.2 and the other rules that named PROGRESS or
`docs/plans/` name the working documents outside git; DOC-1.9 is new;
`standard` no longer checks PROGRESS's budget; AGENTS.md drops
`docs/plans/`. ECO-013 and ECO-039 are amended. Each project deletes its
working documents from git and neutralises its committed text; their
earlier versions stay in its history.

## ECO-117 An unknown path answers 404; an unknown admin path checks the key first

**Decision.** A GUI's server answers a path that no route serves with `404`,
never with a page: under `/api/` with the error document of `not_found`,
elsewhere with a plain `404` or its own not-found page (DEV-15.20). A path
under the admin API that no admin route serves is an admin route: it checks
the key (or the app's sign-in) first and answers `401`, and with a valid key
`404 not_found` (DEV-15.13).

**Why.** A check of the admin paths behind the edge's sign-in found three
answers to the same unknown paths. Obserwator answered every path under
`/api/admin` with `401` until the key was given, then `404`; Hydrolog answered
`404` at once; Hydrograf's nginx fell back to the start page, so `/api/admin`,
every former `/api/` route of before its `/api/v1/` and any mistyped page
answered `200` with HTML. No admin data were served, but a client took a page
for an answer, and the answers differed by app.

**Rejected.** `404` under the admin API before the key check: a caller without
the key would learn which admin routes exist. A rule of the edge on the bare
`/api/admin`: no app serves it, the answer belongs in the apps, and the edge
keeps the three patterns of ECO-098.

**Consequence.** Standard 1.11: DEV-15.20 is new, DEV-15.13 changes. Hydrograf
drops its nginx fallback to `index.html`, answers `/api/` paths outside its
locations with `404 not_found` and gives its admin API a catch-all behind the
key; Hydrolog adds a catch-all under `/api/admin`. Obserwator and Archiwista
already answer so.


## ECO-118 One health path for every server, never counted

**Decision.** Every HTTP server of the ecosystem, a REST server and a GUI's
server alike, answers `GET` and `HEAD` `/health` at its root without
authentication, with `Cache-Control: no-store` and a JSON object with at least
`status` and `version`: `200` and `status: "ok"`, or `503` and
`status: "failed"` with a `reason` code, never an exception's text
(AGI-6.11). `failed` is only for a dependency the server owns and cannot
answer without, its database or its store; it reads no data of the tool and
calls no provider and no other tool, and another tool being down is
`source_unavailable` on the request that needs it, while `/health` stays
`ok`. A front such as Latarnik uses the same words. A public GUI neither
limits nor counts it (DEV-15.21); every server logs it as any other request.
Uptime monitors check this path only; `/api/v1/server` (AGI-6.7) stays the
address of discovery. DEV-15.9 and DEV-15.11 name the exception.

**Why.** A deployment's monitors asked the GUIs what visitors ask. A check of
Hydrolog's start page every 15 minutes made nearly every page view of a day,
and each monitor of a tool was a visitor of each day, at about ten real
visitors a day, so the totals of DEV-15.11 described the monitors. The servers
were checked at four different addresses: Hydrograf and Obserwator's REST
server had `/health`, Obserwator's and Hydrolog's GUIs had none, the servers on
Szkarpawa and Kartograf's had none, and Archiwista had only `/api/v1/health`,
its full, polled state.

Revised on 2026-12-16, before the standard's publication: a `200` whatever
the state hid a server that cannot answer from a monitor that reads the
code, and words of their own (`healthy`, `unhealthy`, `unavailable`) would
need a rule per server. A front such as Latarnik shows a site as down when
the `/health` of its server fails, so a server that answered `failed`
because a tool it calls was down would hide the pages that work without
that tool.

**Rejected.** `/api/v1/server` as the monitors' path for REST servers: it
describes a server, is cached and is heavier, and GUIs would still need another
path, so a monitor would have to know which kind of server it checks. Leaving
monitors out of the totals by their User-Agent: a header anyone sets, and a
rule per monitor. An admin path for monitors: it would need the key on every
monitor, and a wrong key is an alert of its own. Leaving the access log out for
`/health`: one line a minute is within the 14 days of DEV-12.6, and a monitor's
requests stay visible in an incident. `200` with another word when the server
cannot answer (`unhealthy`): a monitor that reads the code takes it for up.
`failed` for a tool or a provider the server calls: one tool down would take
down the pages of every server that calls it, so the request that needs the
tool answers `source_unavailable` instead. An exception's text as the
reason: it can hold a path, an address or a connection string and changes
with each library, where a code does not.

**Consequence.** Standard 1.11: AGI-6.11 and DEV-15.21 are new; AGI-6.7,
DEV-15.9 and DEV-15.11 change. Obserwator and Hydrolog add `/health` to their
GUIs; Szkarpawa adds it to the server of every tool built on it and Kartograf to
its server; Obserwator's REST server answers it with `no-store`; Archiwista
adds it at its root and keeps its full state at `/api/v1/health`; Hydrograf
adds `HEAD` and `no-store` and answers `503` `failed` when its database does
not answer (AGI-6.11 lets it check its database); Latarnik answers its own
`/health` with the same words.

## ECO-119 One API page of the kit for every REST server

**Decision.** Every REST server shows its OpenAPI document (AGI-6.2) in the
kit's API page (AGI-6.12): `nogat-api-docs.html`, `.js` and `.css` of Nogat's
`design/kit/`, copied byte for byte (DEV-15.6) and served at
`/api/v1/docs/`, where the page reads `../openapi.json`. It draws the
document in the ecosystem's look and in both themes: the `info` and the
servers, then the operations by tag, each with its method, path, summary,
description, access, parameters, request body, responses with their error
codes, examples and `operationId`, the document's own `$ref`s followed,
`#<operationId>` a link to each and a filter over them. Every string of the
document is text; Markdown stays as written but for paragraphs, line breaks
and http or https links. Every address is relative, so one page works at any
prefix with no edit. It loads nothing from another server, runs under CSP
`default-src 'self'` with no inline script or style and calls no operation.
`/api/v1/docs` answers `308` to `docs/`, a documentation page a release
served answers `308` to the page, and `docs` joins `server` and `jobs` as a
reserved group (AGI-6.1). The three files are answered with
`Cache-Control: no-cache`: their names carry no version, so a browser keeps
them but asks before each use, and a server's new release is never drawn by
the script of its previous one. The kit becomes `1.6.0`, a minor: it gains
files and changes none.

**Why.** Decided on 2026-12-15. A person reading a server's API met a
different page on each, or none. Obserwator's REST server serves FastAPI's
Swagger UI at `/docs` and ReDoc at `/redoc`, both loaded from
cdn.jsdelivr.net and ReDoc's fonts from Google Fonts, so a visitor's browser
asks third parties and the server sends no `Content-Security-Policy`.
Archiwista vendors Swagger UI 5.33.3, 1.8 MB, at `/api/docs` in its local
mode only. Hydrograf behind its proxy, Kartograf and the servers of the
tools on Szkarpawa show only the JSON, 83 KB of it for Statystyk and 204 KB
for Kartograf.

**Rejected.** Swagger UI or ReDoc vendored in each repository: about 1.5 MB
of script per copy, released on its own cadence, so each copy is one more
dependency to follow and audit; its look is not the ecosystem's, and its
„try it out” calls the API from the page, which a public server's limits and
keys do not want. Either from a CDN: a third party's script and fonts in
every visitor's browser, which DEV-15.7 rules out for a GUI. The JSON alone:
no reading for a person. A page of each server's own: the divergence this
decision ends.

**Consequence.** Standard 1.11: AGI-6.12 is new, AGI-6.1 reserves `docs`,
DEV-15.6 names the API page among the files Szkarpawa copies, and ECO-106 is
amended. The kit `1.6.0` adds `nogat-api-docs.html`, `.js` and `.css`;
`design/README.md` gives the serving contract, the specimen
`design/specimen-api-docs.html` shows the page on a sample document and
`tests/browser/test_api_docs.py` runs it. Each project adopts it in its own
repository: Szkarpawa serves it for every tool on it (Hydrolog, Statystyk,
Meteorolog, Oceanolog); Kartograf from its server; Obserwator's REST server
drops Swagger UI and ReDoc, answers `/docs` and `/redoc` with `308` and
serves `/api/v1/openapi.json`, which AGI-6.2 already requires; Archiwista
replaces its Swagger UI at `/api/docs`, and since the page sends no header of
its own, its session's cookie alone reads the document; Hydrograf serves it
from its backend, its proxy passing the whole of `/api/v1/docs/` on.

## ECO-120 Latarnik, the required front of a public deployment; the tools serve computation

**Amended (2026-12-24):** the front composes `tileMatrixSets` too: a tool's
description of a tile set passes unchanged and links its tile matrix set at the
front's address, so without it the link leads nowhere (AGI-6.9).

**Amended (2026-12-25):** a tool's release without its GUI no longer waits for
seven days of its page on Latarnik; the condition stands twice below, in the
Decision and in the Consequence. It protected the users of a deployment, and a
release changes no deployment: the installed version serves the old page until
the deployment has Latarnik and takes the release. The seven days without a
rollback now come before one thing only, the deletion of the data the old GUI
kept. A tool's CHANGELOG says that a deployment installs Latarnik first or stays
at the last release with the page. A tool past `1.0` still removes its GUI in a
major (REL-1.1).

**Decision.** A public deployment runs Latarnik, profile `app`, in front of
every GUI it opens to others, and Latarnik's repository is private. Latarnik is
the one place of the users' data and of the duties toward them: the pages and
their files, the page-only routes, „Zgłoś uwagę”, the daily totals, the admin
panel, the regulamin, the access logs and the limits per person. Each GUI keeps
a host of its own, on which Latarnik serves the page, answers
`GET /api/v1/server` with every service of the deployment and `/health` with
the state of the computations the page needs, `503` while one is unreachable or
unsupported, and passes the rest of `/api/v1/` and `/ogcapi/` to the GUI's
computation at an address the deployment sets. Latarnik's own address is a
starting point, with `GET /api/v1/server` and `/health`, and one OGC API point
over every tool's collections: Latarnik composes its landing page,
`conformance` and `collections` from the tools' own and passes each
collection's paths unchanged to the tool that owns it, each collection's id
unique in the ecosystem and registered. A tool serves computation only: CLI,
library, MCP and a REST server with `/health`, the kit's API page and, where it
serves map data, OGC API under `/ogcapi/` (Obserwator's features, Hydrograf's
map tiles as OGC API – Tiles), through which it works alone on one computer
(Zen 10). It serves no GUI: `<tool> gui serve`, its page-only routes, reports,
totals, admin panel and regulamin go, with no shim, in its first release after
its page has run on Latarnik for seven consecutive days without a rollback, a
tool past `1.0` in its next major (REL-1.1). Hydrograf, an `app`, keeps the
operator interface that runs its instance rather than serving its users until a
Latarnik serving its local network has an admin panel able to take those
operator sections (resources, cleanup, data preparation, the sewer network):
its routes under `/api/admin/` (DEV-15.22), reachable on that local network
only, over HTTPS behind the network's edge. The link from Latarnik to a tool's
server, and from a tool to another it calls, is authenticated by a key per
client, server and deployment, kept in a key file that names each client
(AGI-6.13), over loopback, a private network the deployment controls, or TLS.
The servers' common HTTP layer, the key's check, the limits per key, the
trusted proxy and the client between tools included, is Tuga's, a public
library on which Szkarpawa and Latarnik build, and whose layer the other
servers take with their key before they move onto it at their next rework; the
rules stay this standard's, and Tuga's conformance suite checks a server
against them. A person's identity ends at Latarnik: a tool receives no client
address and counts the front as one client, which runs no command that needs
the tool's own key. Latarnik checks each tool's version, API major and commands
against what a page needs, and answers the page of a computation that is
unreachable or unsupported with `503` and `Retry-After`. Archiwista keeps its
GUI, its accounts and its one process, and follows the same HTTP surface
(DEV-15.22); serving local networks, it keeps no regulamin, and a public
demonstration of it shows a short notice read from a file its deployment names.
Goniec connects by default to Latarnik's own address and reads through it,
read-only, cached and limited per person, every tool's collections at its OGC
API point and each tool's `/api/v1` at the host `nogat-server/1` names; keys a
front may later give its own clients change neither a tool nor Goniec. The
kit's GUI components become Latarnik's, and so does the regulamin, the template
for other operators included, whose versions are written only in Latarnik:
`design/kit/` keeps the API page that the tools serve (AGI-6.12), `design/` the
visual identity, and the rules that cite the components or a public GUI's
duties, DEV-15.4, DEV-15.5 and DEV-15.7 to DEV-15.19, leave the standard. A
project whose `visibility` is `private` has no routes in the routing table, no
linked guide and no place in a release set, and no public project depends on
it.

**Why.** A deployment's computation is to move to other resources, and its
GUIs, which serve its users and hold their data, may move first, to a provider
under a data processing agreement. With one front the users' data, the
regulamin and the limits stay in one place wherever the computation runs, and a
computation that sees only the front holds no personal data and can run
anywhere. Each public GUI repeated these duties in its own server and in its
own form: five bootstrap documents, two prefixes and three key names for the
admin API, three ways of reporting the totals; one page ran on a private API of
26 routes beside its tool's REST server. A page and the API it calls are now
released apart, so the front checks the computation before it serves the page.
One OGC API point at the front's own address gives QGIS one connection to every
tool's collections, while the front composes only the three documents that list
them and changes no byte of a tool's answer. Every server repeated the same
HTTP layer, so one library carries it, and its conformance suite checks each
server against these rules.

**Rejected.** Latarnik optional and each tool keeping its GUI (ECO-095): every
tool would keep the duties. The pages kept in each tool and served by Latarnik
from the tool's release: every computation's release would still carry a GUI.
Mutual TLS, or signed short-lived assertions, on the link: certificates or
signing keys in every tool to prove one claim, that a request is the front's,
which a key per tool proves over an encrypted link; signed assertions stay the
way to carry accounts. The client's address forwarded to the tools: they would
hold personal data again. One host for every GUI with a path each: every
published address would move, and the pages would share one origin. The GUI
rules kept in the standard: they would cite components that are no longer
public and bind no public project but Archiwista, which keeps its own copy. A
reference module of the front key in Nogat, copied into each server: each would
still build the limits, the trusted proxy and the client around it, which one
library carries whole. A group `tiles` reserved in `/api/v1` for map tiles:
QGIS reads no such path as a map source, while it opens OGC API – Tiles with
their style. The front's own address as a starting point only: a connection per
tool in QGIS; two tools' whole `/ogcapi/` trees passed through one address: two
landing pages on one path, and answers the front would have to rewrite. The
regulamin kept public: a template for operators whose deployment needs the
private front anyway.

**Consequence.** ECO-094 and ECO-095 are amended, ECO-113 and ECO-084 are
amended for the captures a serving host other than the computing host makes on
a front's demand, and ECO-058's stage 2 is the required front. ECO-062,
ECO-067, ECO-098, ECO-117 and ECO-118 hold for the GUIs Latarnik and Archiwista
serve; ECO-106 and ECO-119 hold for the API page. In standard 1.12: DEV §1 (the
profiles and a private project), DEV §15 (DEV-15.4, DEV-15.5 and DEV-15.7 to
DEV-15.19 retired, DEV-15.6 and DEV-15.21 reworded, DEV-15.22 new), DEV-12.4
(`site`), DEV-18.1, AGI-6.1 (map tiles under `/ogcapi/`), AGI-6.2 (a relative
`servers` that names `/api/v1`, a security scheme for every protected
operation), AGI-6.7 to AGI-6.11 (AGI-6.10 also names the path parameter
`job_id`), HUB-1.1, HUB-2.1, HUB-2.9, HUB-4.3 and REL-6.1 change, and AGI-6.13
is new. Within version 1 (AGI-4.1), `nogat-log/1` gains `site` and the
descriptions of `nogat-server/1` change; the meanings of `unauthorized` and
`forbidden` name the reasons `front_key_missing`, `front_key_invalid` and
`public_read_only`. The kit becomes `2.0.0`, the API page alone: the
regulamin's files and `scripts/terms.py` with its tests leave Nogat with the
components, their history staying. The registry marks Latarnik `private`, drops
its dependency on Archiwista and adds one on Statystyk; Goniec's entry names
the front's contract, no private project; each project with OGC API lists its
collections' ids, which `validate` keeps unique; each tool's `interfaces.gui`
and the routes naming `gui serve` go with its GUI, Obserwator's profile `app`
with its `v4.0.0`, and the schema's `interfaces.gui` with the last of them;
`validate`, `agents` and `set` leave private projects out. Each project changes
on its own, producers first: Tuga, then Szkarpawa on it with the front key for
its tools, and Kartograf's, Hydrograf's and Obserwator's front key through
Tuga's layer; Hydrograf's page-only routes out of `/api/v1` and its map tiles
under `/ogcapi/`; Obserwator's REST conformance and its page's commands in
`3.x` minors; Archiwista's page-only routes under `/api/` and its copy of the
regulamin removed. Then Latarnik takes the pages one at a time, and each tool
removes its GUI in its first release after seven consecutive days of its page
on Latarnik without a rollback; Obserwator deprecates its GUI in a `3.x` minor
and removes it in `v4.0.0` (REL-1.1). Hydrograf's operator interface stays when
its GUI goes, its routes moved under `/api/admin/`, reachable on its local
network only, until a Latarnik serving that network has an admin panel able to
take those operator sections (resources, cleanup, data preparation, the sewer
network). Published code stays available under its licence.

## ECO-121 Credentials in key files at fixed paths, never on a command line, in a unit or in a log

**Amended by ECO-125 (2026-12-23):** the variable `<NAME>` never holds a
credential, a person's one-off command included; the fixed key file is read
first and the file of `<NAME>_FILE` second.

**Decision.** A credential a project reads (a key, a token, a provider's
account) comes from its key file, `<config>/nogat/keys/<project>-<name>.key`,
mode `0600` (or `0640` with a group a container's user belongs to), or from
another file named by `<NAME>_FILE`; a deployment's own scripts keep theirs in
`<config>/nogat/secrets/`. The variable `<NAME>` holds a credential only for
a person's one-off command. Nothing secret is written on a command line, in a
unit file, in a compose `environment` or in a log (DEV-13.1, DEV-18.4,
AGI-3.5, DEV-15.13).

**Why.** Decided on 2026-12-16. An environment variable or a command line is
visible in the process list, passes to every child process and ends up in
logs, and a unit file can be read by every account of its host; a file of
mode `0600` at a known path is read by its owner alone and is found the same
way on every host. The admin key of a GUI already had its file (DEV-15.13),
so one rule now covers every credential.

**Rejected.** Environment variables only, the rule until now: a service's
secrets would stay in its environment, which every child process inherits,
and in the unit or compose file that sets it.

**Consequence.** Standard 1.11: DEV-13.1, DEV-18.4, AGI-3.5 and DEV-15.13
change; ECO-028 and ECO-067 are amended. Each tool and app adopts the rule in
its own repository, and each deployment moves its secrets out of unit files,
compose `environment` and command lines. Encrypted credentials that the
service manager hands to a service follow host by host; a service reads them
through `<NAME>_FILE` as well.

## ECO-122 Plan branches and light checks per step, rounds released before `nogat`, GitHub Releases by hand, outside consumers and tag pins

**Decision.** A cross-project plan (HUB-5.2) works in stages. Per stage, each
repository it changes has an integration branch `plan/stage-<n>`, created
from `develop`, and per step a branch `step/<id>-<slug>` from it, merged into
it with `--no-ff` (DEV-3.1, DEV-3.4). A consumer's light check may install a
producer's local plan branch, never committed; the plan branch reaches
`develop` by one pull request at the stage's milestone, where pins to
unreleased commits move, and a pin to a producer's released tag may be
committed in a step. On a step branch the light check (`ruff format --check`
and `ruff check` on the changed files, mypy on the changed packages, pytest
of the tests the change touches, the commit rules of DEV-4.1 to DEV-4.3)
replaces the gate before a commit; the gate runs on the plan branch at the
milestone, before its pull request merges (DEV-7.6). A verified round may
release members without `nogat`; the next `nogat` release publishes the set,
at the latest at the end of the stage, or, for a round whose standard version
stays in preparation, with that version (REL-6.6). An interim practice, like
ECO-037's install of `nogat` from git until its members are on PyPI: until a
project has a release workflow (ADOPTION_PLAN 6.1), the author creates its
GitHub Release from the CHANGELOG section after the tag (REL-2.1 step 5);
PyPI and the MCP Registry follow in phase 6 (6.2, 6.3).

The registry's `outside_consumers` lists the consumers that are not members
of a set and pin members at their own pace, Hydraulik and Retman: `set check`
lists their pins that differ from the set as `outside` and does not fail on
them, and every other consumer holds the set's commits. A pin by tag is a
commit pin when the tag, peeled in the producer's fetched checkout, names the
member's commit in the set; a tag missing from that checkout makes the
consumer `unreadable`, never `ok`. `set check` reads `members.toml` and the
consumers' manifests and writes nothing; its table, outside rows included,
stays with the working documents outside the repository, never in
`release-sets/` (REL-5.3, REL-6.4, HUB-4.9).

**Why.** Decided on 2026-12-16, for plans of many small steps across the
ecosystem's repositories. The full gate of the largest members takes up to
about an hour, so a gate before every commit of a step costs more than the
step; the tests of the modules a step touches find its own faults in
minutes, and what it breaks elsewhere is found once per stage, by the
milestone's gates, the candidate and its verification on pushed heads. One
pull request per repository and stage keeps half a stage and pins to
unreleased commits out of `develop`, and `--no-ff` keeps each step one merge
in the plan branch's history. A verified member need not wait for `nogat`,
whose release publishes a standard version (HUB-6.1) that a later stage may
still be writing. No project has a workflow that runs on a tag, so nothing
creates the GitHub Release that step 5 of REL-2.1 leaves to CI.

Hydraulik and Retman are not members (ECO-074) and move their pins in their
own sessions: a check that fails on their pins stays red for pins no round
moves, and one that skips them hides how far they lag. The list names how a
consumer pins, not a set's members, which each set's `members.toml` still
names (ECO-074). Oceanolog and Koga pin the members' new tags with each
round, so the check holds them like any other consumer. A consumer at a
member's released tag (REL-5.1) installs the set's commit, yet the check
counted it as no commit pin; comparing the commit the tag names counts an
annotated tag as its commit, and a tag the checkout lacks is never taken for
a match. The record of a set is public, and a consumer need not be.

**Rejected.** The gate before every commit of a step: a stage would spend
its time in gates, for faults the milestone's gates find as well. Each step
merged into `develop` by its own pull request: a CI run and an approval
(DEV-3.3) per step, and `develop` carrying half a stage. A `nogat` release
with every round: the members' releases would wait for a standard version a
later stage is still writing, or that version would be published unfinished.
Tags without GitHub Releases until the release workflows exist: a round's
releases would have no notes where consumers look for them (REL §3).
Oceanolog and Koga outside as well: no check would hold their pins, and a
member's change that breaks them would pass. `set check` writing the outside
consumers' pins into `members.toml`: the check would write, and a private
consumer's pins would enter a set's public record. A pin by tag left as no
commit pin: a consumer at a member's released tag would fail the check
although it installs the set's commit.

**Consequence.** Standard 1.11: DEV-3.1, DEV-3.4, DEV-7.6, REL-5.3, REL-6.4,
REL-6.6, HUB-2.1 and HUB-4.9 change. The registry lists Hydraulik and Retman
in `outside_consumers` and gives Statystyk, Meteorolog, Oceanolog and Koga
their `python_manifests`, so `set apply` rewrites their pins and `set check`
reads them. The first plan to work this way publishes the round of its first
stage by `nogat` v0.11.0 with standard 1.11, and the rounds of its fourth
stage by v0.12.0 with standard 1.12. The interim practice ends for each
project with its release workflow (ADOPTION_PLAN 6.1), and the members'
first PyPI releases and MCP Registry entries follow it (6.2, 6.3).

## ECO-123 Committed interface snapshots and a checker at candidate commits

**Amended (2026-12-24):** `NC-CALLS` also checks the calls of a producer that
the registry declares as a program or a server (HUB-2.6), which no manifest
pins: at its commit in the candidate, else its branch. An outside consumer's
are checked against the producer's newest release, and what is found there is
marked `outside`, since that consumer pins no version of it.

**Decision.** Every project with an interface commits `interface/` in format
`nogat-interface/1`, with `catalog.json`, `cli.json`, `mcp.json`,
`openapi.json`, `routes.json`, `library.json`, `config.json`, `errors.json`
and `calls.json` wherever it can produce them. Generated members carry
`<project>-<kind>/1`; catalogs keep `<tool>-commands/1` and OpenAPI its
native format. `catalog.json` contains the complete unmodified catalog:
when the full `commands schema --json` exceeds DOC-1.7 or needs a selection,
enumerate `commands list --json` and assemble the unmodified entries from
`commands schema --command "<group> <verb>" --json`. The CLI tree is distinct
from that business catalog; `routes.json` includes every route of every
ASGI app, even pages and private routes; `library.json` lists `__all__` and
signatures; `config.json` records every key with its non-secret default or
`secret: true` without a credential value or default; `calls.json` records
the cross-project command lines and REST calls of a project's code and
documented examples, never those an operator stored in a deployment (its
projects, its schedules), which are checked when that deployment is updated.
An app that lacks
`config show` or a catalog commits the members it can generate and lists
each absent member by name and reason in `interface/README.md`. Nogat's
`schemas/interface/interface-1.schema.json` describes the assembled
snapshot; projects never copy it, only the Nogat checker reads it. Each
project's gate fails on a stale snapshot.

Nogat's `uv run scripts/ecosystem.py conformance` reads the snapshots from
git at the candidate's member commits, never starting those projects. Its
rules are `NC-SCHEMA`, `NC-ERR`, `NC-PARITY`, `NC-COPIES`, `NC-NAMES`,
`NC-UNITS`, `NC-LIB`, `NC-CALLS`, `NC-PINS`, `NC-HTTP`, `NC-DEPLOY`, `NC-CLI`
and `NC-DATA`; each rule applies to every project's own interface, including
Oceanolog and Koga. Nogat's gate runs only the checker's fixture tests,
never a run across repositories. A rule's known findings enter Nogat's
baselines once, in the Nogat step that adds the rule or writes the first
baselines; afterwards they only shrink, and only a Nogat step whose plan
names the change may edit a baseline. The one exception: when a pin moves
from a release without a snapshot (`old_pin`) to one that has it, the older
findings that become visible enter once, in a step that names them.

The registry's `outside_consumers` names Hydraulik and Retman (and may name
Latarnik later). Every rule still applies to an outside consumer's own
interface. Only its `NC-LIB`, `NC-CALLS` or `NC-PINS` finding caused by a
producer version newer than its own pin is marked `outside`: list it with
the `request` issue in that consumer's repository, never fail on it and
never baseline it; a finding against its pinned version fails normally.
Until Retman has a snapshot, only its imports are read. A private project's
checker run and baseline remain in that project's repository.

**Why.** A checked-in snapshot shows interface changes at review time, and
the project's gate catches a stale one. Nogat's CI has only Nogat checked
out, so its gate cannot safely check floating refs in other repositories;
candidate commits give the cross-project run a reproducible input. Keeping
the schema in Nogat avoids asking projects to copy it before the standard
is tagged; limited outside findings keep a lagging pin visible without
exempting a consumer's own broken interface.

**Rejected.** Run the checker across projects in Nogat's gate: an unrelated
merge into a producer could make that gate red. Copy the new schema into
each project: no released standard yet carries it. Exempt every outside
consumer finding: a broken local interface would pass unnoticed. Store a
private project's findings in Nogat's public baseline: it would disclose
private project details.

**Consequence.** Standard 1.11 adds AGI-4.5 to AGI-4.7 and DEV-11.4. The
checker and its candidate run, rules and baseline workflow enter in their
own stages; the source snapshots are committed by the projects.

## ECO-124 Candidate API and CLI comparison tables from committed snapshots

**Decision.** `ecosystem.py` generates two deterministic human-readable
comparison tables from the candidate members' committed `interface/`
snapshots: API from `openapi.json` and `routes.json`, CLI from
`catalog.json` and `cli.json`. Their Markdown is committed in Nogat's
`docs/`, includes an inconsistencies section in each table, and is
generated by the checker in the step that adds it, after the snapshot
readers; it never starts a candidate member.

**Why.** Comparing the same committed inputs used by the checker makes
differences between projects visible to reviewers without a second
manual register of their interfaces.

**Rejected.** Tables typed by hand or produced from live member
installations: either could disagree with the candidate's recorded
interfaces and change between runs.

**Consequence.** Standard 1.11 records the comparison outputs; the checker's
step adds their generator and its reproducibility tests.

## ECO-125 Deployments: an account per service, encrypted credentials, registered ports, one table of addresses

**Decision.** On a production host each service runs as a system unit on an
account of its own, the host's services sharing one data group, one
`nogat.toml` named by `NOGAT_CONFIG` and one rule for the modes of directories
(DEV-18.8, DEV-18.9). A credential comes only from a file: the fixed key file
first, then the one `<NAME>_FILE` names, which on a production host is the
service manager's encrypted credential; a variable that holds the value is
refused, for a one-off command too (DEV-13.1, DEV-18.4), and `config show`
names the file each credential comes from (DEV-18.6). A caller finds a
computation in one table of `nogat.toml` keyed by service (DEV-18.1). The
registry gives every server a default port of its own (HUB-2.10). A
deployment's jobs log to the journal, kept 14 days (DEV-12.10).

**Why.** A value in the environment passes to every child process, and an
exception for a person's command kept that path open in every reader. Services
on one account read each other's secrets, and an encrypted credential leaves
none in a copy of the disk or a backup. The fixed file is read first so that a
tool on a person's computer needs no setting; a file forgotten there on a host
would hide the unit's credential, which `config show` therefore shows. One
table moves a computation by one line, and its keys are services because two
versions of one tool may serve side by side. Six servers had the default port
8070, and none was registered. Some jobs wrote to files that nothing deleted.

**Rejected.** Containers for every service: an image pays only where native
builds or a database need one. One production account: it protects from the
agents but not one service from another. An environment variable that overrides
an address: a second place to look for it. A front as the address registry of
the tools: they would need the front to work. Job logs in files each job
deletes: the deletion would be written in every job.

**Consequence.** Standard 1.12: DEV-12.7, DEV-13.1, DEV-17.6, DEV-18.1,
DEV-18.4, DEV-18.6, AGI-3.5 and HUB-2.1 change, and DEV-12.10, DEV-18.8,
DEV-18.9 and HUB-2.10 are new; ECO-066, ECO-073 and ECO-121 are amended. Each
server moves to its registered port and each reader to the order of files in
its own repository; a tool past `1.0` keeps a deprecated name or port until its
next major (REL-1.1). Each host moves to accounts and encrypted credentials
after a trial of its own.

## ECO-126 Public modules a project names beside its top level

**Decision.** Beside `__all__` of its top-level package a project may name
modules public, each with an `__all__` of its own. `library.json` lists each
with its names and signatures, and the checker accepts an import from them and
refuses every other submodule (AGI-7.1, `NC-LIB`).

**Why.** Frameworks and producers serve consumers with narrow needs: the tests
of a tool, the hooks of a server, a client with an extra of its own. Their
consumers imported private modules, since the top level could offer these names
only by loading them for every caller, against AGI-7.3.

**Rejected.** Every name on the top level: heavy imports and one crowded
namespace. Every module without a leading underscore public: a producer would
promise modules it never meant to, and could move none. A list kept only in the
documentation: the checker could not read it.

**Consequence.** Standard 1.12 amends AGI-7.1; `nogat-interface/1` takes the
optional `modules` in `library.json`, within the same version (AGI-4.1). Each
producer decides which modules it names, and its consumers' findings leave the
baselines as it does.

## ECO-127 What a web page can make a browser send: a server's hosts, writes and bodies

**Decision.** A server without a key file answers only for the hosts it knows
and takes no write from a page of another site; every server takes only the
body types it names and no path with a control character. An IPv6 client is
counted by its /64 network, and `X-Forwarded-Prefix` is read only from a proxy
that a setting says sets it (AGI-6.9). Tuga's layer does all of this, and its
conformance suite has a case for the hosts, the writes, the bodies, the prefix
and such a path.

**Why.** A server on 127.0.0.1 is no private one: any page a person opens may
post to it, and one that points a name of its own at this computer (DNS
rebinding) reads its answers as those of its own site. An empty CORS stops
neither the write nor the rebound read. One subscriber holds a whole /64 and
could take a new address for each request. A proxy that does not know
`X-Forwarded-Prefix` passes on the one its visitor sent, and the links of an
OGC API would then lead where the visitor chose. A router whose pattern ends in
`$` matches a path with a line feed at its end, so a check by the path missed a
keyed run.

**Rejected.** CORS alone: it hides an answer and lets the write happen. A token
in each page: a tool's server has no page to give it. The same checks for a
request with a client's key: no page holds the key, and a front names hosts the
tool does not know. `415` for the body: the error registry has no code with it.
Refusing `/health` under another name: a monitor calls it by an address or a
container's name, and it tells the state and the version only.

**Consequence.** Standard 1.12 amends AGI-6.9. A server reached by another
name, a container's, a network address or the public name of a proxy that keeps
`Host`, names it in its settings, or answers `403`; a server that takes files
names their type; a deployment's proxy sets or clears the three headers.

## ECO-128 How long a server keeps a provider's answer

**Decision.** The tool declares for each source how long its server keeps an
answer. The provider's terms decide where they speak; where they were read and
are silent, current data are asked for again after 10 minutes and served for at
most an hour, an answer read per station for 10 minutes, lists and capabilities
for a day; a source whose terms nobody has read is not kept or served
(AGI-6.8).

**Why.** AGI-6.8 asks for a cache of bounded age and gave no bound, so each
tool would have chosen its own, or none. What a tool receives of operational
data is already kept as a capture (ECO-084), so a cache of minutes forbids
nothing new, and serving stays the operator's switch. Of the terms read, none
forbids a copy, and SMHI asks for a cache in time. Two numbers, not one: with
the same limit for asking and for serving, a request waits at every expiry, and
a provider's outage becomes an error at once.

**Rejected.** No cache until a provider allows it in writing: one request to
the provider per visitor, which providers object to. Obeying every
`Cache-Control`: IMGW-PIB's API sends `no-store` on every answer, a default of
its software and no condition of its terms. 10 minutes and nothing more: every
outage would show at once.

**Consequence.** Standard 1.12 amends AGI-6.8. Each tool with live sources
keeps one table of its declarations, read again when a provider or its terms
change. Tuga's `ProviderCache` keeps an answer no longer than its declaration,
and nothing of a source without one.

## ECO-129 One day per project for what its next major removes

**Decision.** From `1.0.0` a release announces what the next major removes at
least six months ahead, everywhere a client looks, with one day per project,
which may move later and never earlier; `Deprecation` and `Sunset` stand on the
answers of a route that goes away, not on a setting's (REL-1.5).

**Why.** Only a major removes (REL-1.1), so several dates would promise what no
release does. Six months cover a field season or a semester and lie between the
month of a small weather service and the two years of a large platform. The
headers speak of the resource asked for: on a server's mode they would announce
the end of a route that stays, while the one who must act is the operator.

**Rejected.** `Deprecation` without a date: a client learns that and not when.
A day per removal: they differ, yet one major removes all. Twelve months: the
maintainer carries every alias for longer, for clients nobody knows of.

**Consequence.** Standard 1.12 gains REL-1.5. `0.y.z` stays free (REL-1.1), so
today it binds Obserwator alone, for its `4.0.0`.

## ECO-130 The PMAXTP atlas: one source, its edition named, answers kept, no substitute

**Decision.** Obserwator asks IMGW-PIB's current atlas for the cells users ask
for, keeps the answers with their edition and the day they were fetched, asks
again after 30 days, and serves a kept one, saying so, when the source does not
answer. No tool copies the whole atlas without IMGW-PIB's written consent, and
none puts another model's depth in its place. A product names the edition
(DEV-20.2).

**Why.** The API changed its address with the new edition and the old one went
on answering, so a tool served the superseded atlas without knowing it. The
terms ask for the source and the note of processing and do not limit keeping.

**Rejected.** A crawl of about 410 thousand cells: the terms are silent on a
copy of the whole. A stored grid per area, until users need a catchment's mean.
The formula of Bogdanowicz and Stachý as a fallback: it lies well below the
atlas for long rains and does not hold in the mountains, and a wrong number is
worse than an error that names the atlas.

**Consequence.** Standard 1.12 amends DEV-20.2; the lines PS, PP, M and RK
stay. Obserwator moves to the current atlas and names its edition in every
answer, a stored cell of another edition is never read as current, and a reader
of its document carries the edition on.

## ECO-131 A paused project says so, has no routes and names its last day: Retman

**Decision.** A project with `status: paused` has no `routes`, says so in the
first lines of its README with the versions it works with, gets no `request`
issue from a release round, and the decision that pauses it names its last day
(HUB-2.1). Retman is paused from 2026-12-24. By 2027-12-31 it returns or its
repository is archived.

**Why.** Retman works with its tools' commits of November 2026, which lack
later corrections of data and formulas, and the routing table still sent agents
to it. The names of the tools' commands, and then of the fields in their
results, are being settled: a move to the present tools now would be repeated
after each of the two, and one after both does the work once. A pause without
an end is an archive that does not say so, hence the day.

**Rejected.** Retman at the pace of the members: one more repository in every
round, for calls that change again. A `request` issue at every round while it
is paused: a list nobody takes up. An archived repository now: it reads as
abandoned and takes no correction, not even of its notice. No longer an outside
consumer: `set check` would fail on its pins, which stay.

**Consequence.** Standard 1.12 amends HUB-2.1, HUB-2.9 and DOC-12.1;
`validate` refuses the routes of a paused project. Retman gives no PMAXTP, since
its Obserwator reads the superseded atlas (ECO-130), and refuses Obserwator 3.1
and later. It stays in `outside_consumers`. It returns when the names of the
tools' commands and result fields have settled, or earlier when someone needs
it.

## ECO-132 One Polish handbook of applied hydrology, kept in Hydrolog

**Decision.** `docs/podrecznik/` of Hydrolog is the handbook of the whole
ecosystem: Polish, under CC BY 4.0, with the formulas of Hydrolog, Statystyk
and Meteorolog in frames generated from the specs of the tool that computes them
(DOC-1.2). A formula that moves to another tool keeps its chapter. Meteorolog is
a development dependency of Hydrolog for it; no user installs it.

**Why.** When the statistics moved to Statystyk and Meteorolog (ECO-105) their
explanation did not: three chapters stayed only at Hydrolog's tag `v0.13.0`,
where nothing compared them with what the tools compute. The chapters lean on
each other: a design flow needs the frequency of floods, and both need the tests
of homogeneity.

**Rejected.** A part of the handbook in each tool: three generators, licences and
glossaries, and chapters that contradict each other. The handbook in Nogat: the
standard would depend on three tools that depend on it. A repository of its own:
one more member in every round for one folder; it is right when a second author
joins or a printed edition is wanted.

**Consequence.** Standard 1.12 amends DOC-1.2. A changed text of a formula stops
Hydrolog's gate when Hydrolog moves its pin of Statystyk or Meteorolog, until
the translation is reviewed; Hydrolog comes after both in a release round. The
READMEs of the three tools link the handbook.

## ECO-133 One table of units: a text, a suffix, a UCUM code and a CF name

**Decision.** `UNITS` of the formulas reference module gives each unit one row:
its text in documents, forms and docstrings (`m3/s`), its suffix in names
(`_m3_per_s`), its UCUM code and its CF name (CMP-4.3). The suffix follows from
the text by one rule, `/` read as `_per_` in every compound unit, discharge
included; `percent`, `days`, `months`, `years` and `bytes` are words. An
option's `unit` is the text. The names without a suffix are one closed list in
`vocabulary.json` (DEV-8.2).

**Why.** Each tool spelled units in its own way: `°C`, `degC` and a bare `c`;
`_m3s`, `_m3_per_s` and `_ms` for metres per second, which reads as
milliseconds; `threshold` and `max_gap` with no unit at all. The text is what a
person reads in every form and what stored series already hold. UCUM and UDUNITS
contradict each other (`a` is a year in one and an area in the other, `degC` is
unknown to UCUM and `deg` to UDUNITS), so neither can be the one spelling, and a
row holds both.

**Rejected.** The table's key as the value of `unit`: people would read
`m3_per_s` in every form. UCUM codes everywhere: `Cel` and `har` say nothing to a
hydrologist, NetCDF needs UDUNITS anyway, and Manning's coefficient has no code.
`_m3s` as the one exception: an exception to explain in every tool. `_d` and `_a`
for days and years: it would rename correct names in four tools for nothing.

**Consequence.** Standard 1.13 amends CMP-4.3, DEV-8.2, DEV-9.2 and AGI-2.3, and
`NC-UNITS` reports a name that lacks its unit's suffix. Options take their new
names first, each with an alias; the fields of documents follow with the rules of
the data model, so a result may still hold `discharge_m3s` until then. Szkarpawa
and Hydraulik copy the module again.

## ECO-134 One convention of the command line, for every project that has one

**Decision.** AGI §3 is one chapter with one table of its rules. Eight choices stand
behind it:

1. The second word of a command is a verb for an action on data or a store, and
   may be the method or the quantity of a computation (AGI-3.9). No command is
   renamed for this rule.
2. The rules bind every project with a command line, an `app` too; the rules of
   the catalog bind a `tool` only.
3. A renamed name stays accepted through one minor release in `0.y` and until
   the next major from `1.0`, and warns in the result, in the help and in a failed
   run (AGI-3.20). This one rule takes the place of an exception for each round,
   as ECO-101 and ECO-108 were; principle 12 holds from the day the time ends.
4. The rules are those the tools already follow best: one place for the shared
   flags, one form of yes and no, of lists, dates, years and areas, one role for
   each output, one plan that writes nothing, one form of errors and settings
   (AGI-3.10 to AGI-3.18, DEV-18.6).
5. The conventions are shared, not the code: a command line written by hand stays
   where it is and meets the rules in its own code.
6. `server`, `mcp` and `admin` run the program and are no operations of its
   catalog; every other command of a tool is in both (AGI-3.19). A tool serves no
   page, so `gui serve` is no name of the convention (ECO-120); Obserwator's works
   as an old name until its `4.0.0`.
7. `jobs` stays the word of a tool's server (AGI-6.10), but an `app` whose own
   jobs are its product, as Archiwista's are, may have the group `jobs`
   (AGI-6.1). The schemas cannot tell a project's profile, so they allow the
   word and `NC-CLI` refuses it to a `tool`.
8. The shared reasons of an error raise no `computation_version`: consumers carry
   results by the version, and a refusal is none (CMP-2.9).

**Why.** Eleven command lines came from seven parsers, and each differed wherever
the standard was silent: three rules for the place of a flag, five forms of a
list, one of which kept the last value without a word, three ways to name the
CRS of a box, so that four numbers were metres in one tool and degrees in the
next. A person or an agent who knew one tool guessed wrong in another.

**Rejected.** A verb in every command: about ninety names changed, `hydrolog tc
faa` among them, for no clearer meaning. The rules for `tool` alone: the two
command lines an operator uses most would stay outside. Every command line on
Szkarpawa: weeks of work to exchange parsers that can follow the same rules. No
aliases in `0.y`: every script and stored call breaks on the day of a release.
One shared module that builds the error document: the document has its schema,
and a test of each program's behaviour finds a wrong one.

**Consequence.** Standard 1.13: AGI-3.1 to AGI-3.8, AGI-2.2, AGI-2.4, AGI-9.2,
DEV-12.2, DEV-18.6, DEV-19.1, DEV-19.10, DEV-19.17 and ERR-1 are amended;
AGI-3.9 to AGI-3.21 are new; CMP-2.9 is amended. No code of the error registry changes; of
`schemas/agent/`, `commands-1` allows the group `jobs` and refuses `docs`
(AGI-6.1 amended). Each tool renames in one minor release, with aliases;
Obserwator adds the new names in a `3.x` release and removes the old ones in its
`4.0.0`.

## ECO-135 One data model for the whole ecosystem, decided as a whole

**Decision.** [DATA_MODEL.md](DATA_MODEL.md) is one chapter with one table of its
rules, `DAT-…`. Fifteen choices stand behind it:

1. One decision for the whole model, carried out in one wave, not one for each
   finding.
2. Readers take the new names first, then consumers, then writers. The number of a
   format does not rise for a name in this wave (AGI-4.1), and a stored file is
   never rewritten.
3. A station is the pair of provider and code, `<provider>:<code>` in one text,
   and that text is never a file's name (DAT-2.1).
4. The first part of a dataset key is the area of the data, a provider has one id,
   and the registry keeps providers apart from their data sources (DAT-2.2,
   DAT-2.3).
5. A time without a zone is read as UTC in a person's own file and refused between
   tools; a daily value declares its interval (DAT-3.2, DAT-3.3).
6. The hydrological year runs from 1 November to 31 October and is named after the
   year it ends in, for every provider; Statystyk computes it, others test theirs
   with the same cases (DAT-3.4).
7. Units stand in names with `_per_`, discharge too (ECO-133); a water level stays
   in centimetres as its provider gives it (DAT-4.2).
8. Systems of heights are EPSG codes, with names of our own only where EPSG has
   none; a raster of heights holds both systems; `EPSG:4326` stays and means
   longitude first; areas are planar (DAT §5).
9. Schemas are open, a CSV has CRLF and no byte-order mark, lines are arrays, a
   file that is not JSON names its schema (DAT §6, DAT-7.2).
10. One block tells the origin of a result, inside the present format; the lines
    are derived and a stored array is a copy; a result carried over is known by its
    command, not by the tool that had it; a project with a database keeps its
    provenance in a table (DAT §7).
11. Computed data live on the host that computes them, and every other copy is a
    marked replica; a computation away from home gets its inputs pushed (DAT-8.1).
12. The tool names the current version, and links are a checked cache (DAT-8.2).
13. A source store loses a version only by the operator's own command. A replica is
    outside this: it can be made again (DAT-8.3).
14. One tool per dataset asks the provider, stores are read before providers, a
    program introduces itself, and a failed scheduled download is tried once more
    (DAT §9).
15. The four projects that keep data, Kartograf, Obserwator, Koga and Hydrograf,
    stay under CMP with their conventions, units and control cases (CMP-1.8).

**Why.** The tools agreed on what leaves them, lines, file names and envelopes, and
disagreed on what the numbers mean. One vertical system had six spellings, compared
as text. Days began at 06, 18, 20 or 22 UTC, said only in prose. A station lost its
provider on the way from a series to a result, and a provider had up to five names.
Each defect was found by a reader who had guessed.

**Rejected.** A second version of every format: nothing is released to users
outside but Obserwator, whose old names stay beside the new ones until its next
major. A prefix in every station code: every stored file, index and link would be
rewritten. The provider's country as the scope of a key: a set of the Baltic Sea
has none. Noon UTC for every daily value: up to six hours wrong where the day is
known. A link as the truth about the current version: a share or a copy without
links loses it. Deletion by age: the store holds what a provider may no longer
give. A shared library for the data tools: they need rules and small copied
modules, not one more dependency.

**Consequence.** Standard 1.14: DAT-1.1 to DAT-10.2 and CMP-1.8 are new; DEV-13.2,
DEV-18.7, DEV-19.15, DEV-19.16, DEV-20.6, AGI-4.1 and HUB-2.7 are amended. No code of the error
registry changes: `replica` and `time_without_zone` are reasons, `assumed_utc` and
`unknown_field` notices. Producers and consumers follow HUB-5.2 for what is added, and DAT-1.1 for
what is renamed. Data built before keep their values: areas measured on the
ellipsoid, times of extremes without a zone and results computed with the old
position of a daily value change only when their data are built again for another
reason.

## ECO-136 The CAMELS family: one rule for its data sets; CAMELS-CZ of ČHMÚ under the stricter licence

**Decision.** What ECO-086 decided for CAMELS-PL holds for every data set of the
CAMELS kind (a release of catchments, attributes, forcing and discharge for the
gauges of a country) that the ecosystem takes:

1. The geometry is Kartograf's, a product of its group `hydro`, as published. The
   rest is Obserwator's, under a provider of the data set, joined to the national
   provider whose gauges these are. Obserwator reads the catchments from
   Kartograf's store.
2. Observed discharge that Obserwator already holds from the national provider is
   not built a second time.
3. Each tool pins the releases it reads by the record, the size and sum of the ZIP
   and of each member. A release without a version is named by the id of its record.
   The concept record only tells that a newer one exists.
4. A data set enters only under a licence that allows this use. Where the publisher
   names two licences for the same data, the stricter one binds and is recorded.
5. The id of the provider names the publisher too where another may publish a data
   set of the same name.

CAMELS-CZ of ČHMÚ (Krejčí, Nearing; Zenodo record 17769325, 2025-11-30, DOI
10.5281/zenodo.17769325, concept DOI 10.5281/zenodo.17338510) is a source of the
ecosystem by this rule: the provider `camelschmu`, the data source `camels-cz-chmu`,
the keys `cz.camelschmu.*` in both tools, under CC BY-NC 4.0. DEV §20 gains the rows
LC, LCP and EL at the orders 25 and 26, the short form LCK and DEV-20.17; DEV-20.7
gives it no terms line.

**Why.** The record says CC BY 4.0. The licence file inside its ZIP says that
CC BY-NC 4.0 „applies to all data in this repository”, under the title of the other
licence. A user who trusts the wider one takes the risk for everybody downstream; the
author asked for the stricter one until the authors of the data answer his question
(2026-12-07). An answer for CC BY changes the text of LC and LCK, and DEV-20.17, by an
erratum here.

ECO-088 reads the same facts otherwise for CAMELS-PL, and stays: its description
lists both licences without saying of what, and the record names the one part it
excludes, so nothing there says that the rest is under the stricter one. Here a file
says it of all the data.

ČHMÚ's boundaries, precipitation and temperatures in CAMELS-CZ keep C and CP: they are
its data, as IMGW-PIB's boundaries in CAMELS-PL keep S and P. The discharge equals that
of ČHMÚ's open data within its rounding (nine gauges, 112,239 days). A terms line like RE
would only repeat the link that LC has.

**Rejected.** The licence of the record, as for CAMELS-PL (the file in the ZIP is
plain). To leave the data set out until the answer (the catchments and the forcing are in
no other source, and the default keeps them off every server). The provider `chmu` for it
(its own data are under another licence) and `camels` (that is CAMELS-PL; Charles
University prepares a CAMELS-CZ of its own). The new rows beside L and E (the orders of
all later lines would move in every project's copy, ECO-112). CS and CD for ERA5-Land
(they need the year and the day of a download that CAMELS-CZ does not tell).
Caravan-DE, CAMELS-DE, GRDC-Caravan, EStreams, LamaH-CE and Caravan now: no gauge of
theirs lies in Poland or Czechia that the national providers lack, or their licence
forbids changes.

**Consequence.** Standard 1.14: DEV §20 has two rows and DEV-20.17 more; DEV-20.5 and
DEV-20.7 are amended, ECO-060 and ECO-086 too. The registry has the provider, the source,
Kartograf's product `kartograf-camels-cz` and Obserwator's datasets. The regulamin of a
deployment that turns the data on names CC BY-NC 4.0 and ERA5-Land; its template is
Latarnik's (ECO-120). Order: Nogat, Kartograf, Obserwator, and Archiwista before either of
them writes the data into a shared store (ECO-085).

## ECO-137 `store prune` is the operator's and stays out of the catalog

**Decision.** AGI-3.19 gains one exception: `store prune`, the command by which a
source store loses a version (DAT-8.3), is in `cli.json` and not in the catalog.

**Why.** What is in the catalog is in every server, in `commands batch` and before
every agent. Nothing replaces a version deleted from a source store, and DAT-8.3 lets
the operator alone delete it. Obserwator, the first tool with the command, left it out
for this reason (its ADR-072), against the letter of AGI-3.19.

**Rejected.** The command in the catalog, marked as deleting: each server and each
client would have to honour the mark. The group `admin`: it is an application's, for its
accounts and settings, and DAT-8.3 names the command. An exception for whatever deletes:
a run directory or a cache is made again.

**Consequence.** AGI-3.19 is amended; the checker's `not_in_catalog` passes `store
prune` and nothing else of its kind.

## ECO-138 A file as published does not say that its data were processed

**Decision.** The rows of GUGiK and ČÚZK have two texts: GO and ZO, „pliki w postaci
opublikowanej przez GUGiK, bez zmian” (ČÚZK alike), for a file whose bytes the provider
published, and G and Z, „dane przetworzone”, for everything else. The second stands in
place of the first. A program that makes a product of its own from a file with GO or ZO
writes G or Z (DEV-20.18).

**Why.** G and Z had one text for every product, so a sheet that a script had only
downloaded said that its data were processed (the author's question on 2026-12-27). The
providers ask for the note where the data were changed: GUGiK's conditions
(https://www.gov.pl/web/gugik/ponowne-wykorzystanie-informacji-sektora-publicznego) for
„informację o przetworzeniu informacji”, CC BY 4.0, §3(a)(1)(B), for an indication of
modifications. DEV-20.1 has made this difference for IMGW-PIB from the start.

**Rejected.** To drop the clause on an untouched file (a reader cannot tell „without
changes” from a line that leaves them out). GO and ZO as rows of their own at the end of
the table (they would stand far from G and Z, and a program would have to know that the
pairs exclude each other); in one row the orders of all later lines stay. A second text
for SG and for the border registers (Kartograf only cuts out of SoilGrids; a register's
whole file has the text of its source). To rewrite the lines of files that exist: a sidecar
is never rewritten, and nothing tells afterwards whether a file was changed.

**Consequence.** DEV §20 has GO and ZO in the rows of G and Z and DEV-20.18 more; DEV-20.6,
DEV-20.7, DEV-20.9 and DEV-20.11 are amended, ECO-060 and ECO-068 too. GK and ZK are the
short forms of both. A reader of the lines knows GO and ZO before Kartograf writes them:
the strips of Latarnik and Archiwista, Hydrolog and Hydraulik with that release at the
latest.
