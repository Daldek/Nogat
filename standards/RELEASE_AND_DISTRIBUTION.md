# Release and distribution

Part of standard 1.13 · IDs `REL-…`

---

## 1. Versioning

**REL-1.1** Releases are SemVer `X.Y.Z`, which is also a valid PEP 440
version; no pre-releases are published. Between releases `develop` carries
the PEP 440 version `X.Y.Z.devN` of the next release, which the first change
after a release sets. Tags are annotated `vX.Y.Z` on `main`. In `0.y.z` a
minor bump may break; from `1.0.0` only a major bump may break. The version
has one source: `[project] version`, or `__version__` read dynamically.
*Why:* `X.Y.Z` means the same in both schemes; `.devN` is the only spelling
of an unreleased version.

**REL-1.3** Document schemas (`<tool>-<kind>/<n>`) are versioned independently
of the package (AGI-4.1).

**REL-1.4** Until the first release with its tag on `main`, Nogat's first, then
each project's, every schema, document type, file format, protocol and the kit
are version 1: schema ids `<name>/1` and `<name>-1.schema.json`, file and
database format 1, protocol 1 and kit `1.0.0`. Only the author's consent
changes a version, and only a release with its tag on `main` confirms one. An
agent never raises on its own a repository's package version, a schema id, a
file or database format number, a protocol number or the kit version. Copies of
the kit are compared by their hashes (DEV-15.6), not by its version.
*Why:* ECO-072; nothing is released, so a raised number marks no version
any user could have.

**REL-1.5** From `1.0.0`, a release announces what the next major removes at
least six months before that major: in the CHANGELOG („Deprecated”), in the
CLI's output and help, as `deprecated: true` in OpenAPI and, on an HTTP route
that goes away, in each of its answers as `Deprecation` (RFC 9745), the day it
was deprecated, and `Sunset` (RFC 8594), the earliest day of that major. A
project has one such day, one constant in its code, named in its CHANGELOG. A
release may move it later, never earlier, and moves it when it announces
something less than six months ahead. A setting, a default or a server's mode
is announced to its operator, at start and in `config show`, not by these
headers. An installed version keeps what it has. A security fix need not wait.
*Why:* a client plans by one date, and only a major removes; the headers speak
of the resource asked for, so on a setting they would announce the end of a
route that stays; a date can be postponed but not brought forward (ECO-129).

## 2. Release procedure

**REL-2.1** A release needs the author's approval for each merge and for the
tag (DEV-3.3), and runs in this order:
1. The code is verified: CI is green on `develop`; for a release that is part
   of a release set, the candidate passed REL §6.
2. A pull request `chore/release-X.Y.Z` into `develop` changes only the
   version (`[project] version` or `__version__`, and `server.json` for an MCP
   server), the CHANGELOG heading and date (`[Unreleased]` becomes
   `[X.Y.Z] - YYYY-MM-DD`; breaking changes already carry migration notes),
   `uv.lock` and, in consumers, the pins of ecosystem producers (commit → tag,
   REL-5.3).
3. A pull request `develop` → `main` is merged (DEV-3.6).
4. The author tags that merge commit with the annotated tag `vX.Y.Z`.
5. CI builds the sdist and wheel, checks them (REL-2.3, AGI-10.1), publishes
   to the channels of REL §3 and creates the GitHub Release from the
   CHANGELOG section.

**REL-2.2** Publishing uses PyPI Trusted Publishing (GitHub Actions OIDC); no
API tokens are stored in repositories.

**REL-2.3** A CI job installs the built wheel in a clean environment and runs
the contract tests against it.
*Why:* catches missing package data and `py.typed` before users do (ECO-011).

**REL-2.4** A hotfix is a branch `hotfix/<topic>` from `main`. Its pull
request into `main` carries the fix, the version and the CHANGELOG entry; the
author tags the merge commit; then a pull request `main` → `develop` brings
the fix back (DEV-3.6).

**REL-2.5** A test MUST NOT locate the repository through the path of the
installed package (`Path(<package>.__file__).parents[…]`), and MUST NOT depend
on the package being an editable install. A test that needs a repository file
(`pyproject.toml`, `CHANGELOG.md`, `server.json`, documents) resolves it from
the test file's location (`Path(__file__).resolve().parents[…]`). Members are
installed as wheels by REL-2.3 and by `verify-candidate` (REL-6.5), and a
wheel holds no repository.
*Why:* ECO-053; on 2026-10-25 four tests of Kartograf and the collection of
Archiwista's suite failed in a wheel and passed in an editable install.

## 3. Channels

| Channel | For | Why |
|---|---|---|
| **PyPI** | every package: `nogat-<project>` and `nogat` | One-line install: `uv tool install nogat-<project>` (CLI), `uv add nogat-<project>` (library), `uvx --from "nogat-<project>[mcp]" <tool>-mcp` (MCP server); prerequisite for the MCP Registry |
| **GitHub Releases** | every project | Release notes and tags that consumers pin (REL §5) |
| **MCP Registry** (`registry.modelcontextprotocol.io`) | every MCP server, after its PyPI upload | Official discovery index; stores metadata that points at the PyPI package |

Later, when a user asks: conda-forge (GDAL stack), container images on GHCR
(apps), Zenodo.

**REL-3.1** Distributions are named `nogat-<project>` (ECO-022), and the user
package is `nogat` (HUB §7). A name is reserved by its first upload.

## 4. MCP Registry entry

**REL-4.1** Each MCP server has `server.json` in the repository root:
- `name` `io.github.Daldek/<tool>`;
- `title` and `description` within the budget of DOC-1.7 (DOC-2.3);
- `version` equal to the package version;
- a `packages` entry with `registryType: "pypi"`, `identifier`
  `nogat-<project>`, `version`, `runtimeHint: "uvx"`,
  `transport: {"type": "stdio"}` and the environment variables it reads.

The schema is
https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json.

**REL-4.2** README ends with `<!-- mcp-name: io.github.Daldek/<tool> -->`,
after the last line of DOC-2.1; the registry uses it to verify PyPI
ownership.

**REL-4.3** Publishing to the registry runs in the release workflow after the
PyPI upload (`mcp-publisher` with GitHub OIDC).

## 5. Dependencies between ecosystem projects

**REL-5.1** Before a project is on PyPI, consumers pin its release tag:
`<project> @ git+https://github.com/Daldek/<Project>@vX.Y.Z`, the name being the
one the tag's `pyproject.toml` gives. A package
MUST NOT name such a project without its address in `[project]` `dependencies`
or an extra, even where `[tool.uv.sources]` gives the address; a bare name or a
range is allowed in a dependency group and in a manifest that builds no package
(an `app`, a release set), with the address in `[tool.uv.sources]`.
*Why:* `[tool.uv.sources]` never reaches the package's metadata, so pip and
every installer of the wheel take the name from PyPI, where another author may
hold it.

**REL-5.2** After it is on PyPI, a `tool` depends on a compatible range:
`>=0.9,<0.10` while the producer is `0.y`, `>=1.2,<2` from `1.0`. An `app`
locks exact versions through `uv.lock`.

**REL-5.3** While a producer release is pending, a consumer MAY pin the
producer's commit; it needs the unreleased API to migrate and to pass its own
CI. The consumer's release pull request replaces the commit with the tag
(REL-2.1). A pin by tag is a commit pin when the tag, peeled in the
producer's fetched checkout, names the member's commit in the set (REL-6.4).
Branch pins and editable installs are not committed.
*Why:* ECO-016, ECO-122.

**REL-5.4** The drift report (HUB-4.1; `uv run scripts/ecosystem.py drift`,
`nogat ecosystem drift` once the package exists) reads the pins from the consumers'
manifests and the latest tags from the producers' checkouts and lists the
pins that are behind. Each consumer upgrades in its own session.

**REL-5.6** While a consumer pins a producer by commit (REL-5.3), the range of
producer versions the consumer declares as supported admits the producer's
development versions of the release that is pending: `>=X.Y.0.dev0,<X.(Y+1)`
(`>=0.8.0.dev0,<0.9` for `0.8.0.dev0`; from `1.0` the upper bound is that of
REL-5.2). The consumer's release pull request narrows it to `>=X.Y.0` with
the upper bound of REL-5.2, in the same change that replaces the commit with
the tag (REL-2.1). Every runtime check of the producer's version (a version
gate, a doctor, a manifest, a table of capabilities) uses the declared range
itself, tested with `packaging` `SpecifierSet(range).contains(version,
prereleases=True)`, not a second copy and not a comparison with `X.Y.0`.
*Why:* ECO-053; PEP 440 puts `0.8.0.dev0` below `0.8.0`, so a range that
starts at `0.8.0` refuses the producer's `develop`, which carries the
development version (REL-1.1), and the consumer cannot pass its own CI against
the commit it pins.

## 6. Ecosystem release sets

**REL-6.1** A release set is what one `nogat` release installs: every member
at one release and every third-party package at one exact version, verified
together (REL-6.5). Members are the active public projects, other than Nogat, that
the author names for the set (ECO-074). A member whose registry entry sets
no `distribution.import_name`, an app, is not installed by `nogat`: it is
released by its own tag (REL-2.1) at the set's commits of its producers. The
published set is the `nogat` repository at tag `vX.Y.Z`: its
`pyproject.toml` and its `uv.lock`, universal for Linux, macOS and Windows
(`[tool.uv] environments`). It is not copied elsewhere, and the registry
does not record it.
*Why:* ECO-025, ECO-037, ECO-074.

**REL-6.2** Each third-party package has one version across the set,
development tools (ruff, mypy, pytest, pytest-cov) included. Each member
applies the set through `[tool.uv] constraint-dependencies`, exported from the
set's `uv.lock` and limited to the packages in the member's own lock. Declared
ranges stay ranges (REL-5.2) and contain the set's version.

**REL-6.4** A candidate is a set that is not yet released:
`release-sets/candidate-<N>/` in Nogat holds `members.toml`, the commit of
each member and of every project another one pins, the `README.md` generated
from it, and its `pyproject.toml` and `uv.lock` (as in REL-6.1). The
`pyproject.toml` installs each member with a package, with the extras its
gate installs, from `[tool.uv.sources]` at the `rev` of `members.toml`, and
its `dev` group is the union of the members' `dev` groups; an app is not
installed. `build-constraint-dependencies` of its `[tool.uv]` names one exact
version of every build backend the projects declare (`hatchling`,
`setuptools`), the one place every repository takes them from (DEV-6.3).
Members' development heads may be pinned by commit (REL-5.3); every consumer
pins each of them at the commit of the current candidate, the
highest `<N>`, kept by `uv run scripts/ecosystem.py set
check|apply|bump|readme|verify` (HUB-4.9), except a consumer the registry
lists in `outside_consumers`: not a member, it pins members at its own pace.
A pin by tag is a commit pin when the tag, peeled in the producer's fetched
checkout, names the member's commit in the set.
*Why:* nothing is released without a green run (ECO-025, ECO-122).

**REL-6.5** A candidate is verified by the Nogat workflow `verify-candidate`
(`workflow_dispatch`, defined on `main`), which runs `set verify`. On the CI
runners and Python versions of REL-7.1 it installs the candidate's lock and
runs, from each member checked out at its recorded commit, the offline test
suite and the contract tests with the member's own marker expression and
coverage floor; the contract tests use the producers' public
`<package>.testing` modules (`kartograf.testing`, `obserwator.testing`; the
registry lists each in the producer's `provides` as `<tool>-testing`;
DEV-10.6). The members are installed as wheels (REL-2.5). An app among the
members runs its suite on its own lock, which pins its producers at the
set's commits (`set check`), and a member whose profiles hold no `tool` runs
on Linux only (DEV-7.7). A failure on Windows is reported in the run and does
not fail it, so it blocks no set (ECO-097). The URL of a passing run, recorded
as `runs` in the candidate's `members.toml` and shown in its README, is the
verification record; moving a member drops it. The author MAY also run on
their own machines what CI cannot, such as network shares. A failure is fixed
in the member and produces a new candidate.
*Why:* ECO-037, ECO-053, ECO-077, ECO-097.

**REL-6.6** After verification each member is released by REL-2.1; its
release pull request changes only what REL-2.1 lists, and any other change
needs a new candidate. Members are released producers first, in the order of
the registry's package dependencies (`library` in `via`, HUB-2.6, planned edges
included); a program call or a file read sets no order.
`nogat` is released last by the same procedure; its release pull request puts
the candidate's set in place (`pyproject.toml` and `uv.lock`) with each
member's commit replaced by its tag (HUB-7.2). A verified round MAY release
members without `nogat`; the next `nogat` release publishes the set, at the
latest at the end of the stage (a stage of a cross-project plan, HUB-5.2),
or, for a round whose standard version stays in preparation, with that
version (ECO-122). A security fix between sets is a patch release of the
member and of `nogat`, verified by the same workflow.

## 7. Support

**REL-7.1** Supported: the latest release set (the latest `nogat` release)
and the latest release of each member, on Linux x86_64 and macOS arm64, and
as best effort on Windows x86_64, verified and reported but blocking no
release (the CI runners, DEV-7.7), Python 3.12 or newer as verified.
`requires-python` is `>=3.12`; a set is verified on 3.12 and on the newest
stable Python that CI runs, and the supported Pythons are those the latest set
verified. Nothing else is promised; fixes go forward.
*Why:* ECO-035, ECO-097; Linux is the priority platform, and one maintainer
can support one line.
