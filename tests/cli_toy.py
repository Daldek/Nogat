"""A small program that keeps the convention of the command line (AGI §3).

``CLI_TOY_BREAK`` in the environment names one rule it then breaks: the tests of
``nogat_cli`` run it whole and broken.
"""

import json
import os
import sys
from pathlib import Path
from typing import Any, NoReturn

BROKEN = os.environ.get("CLI_TOY_BREAK", "")
VALUES = {"--length-km", "--input-file", "--output", "--bbox", "--crs"}
SWITCHES = {"--check", "--no-hierarchy", "--hierarchy"}
OLD = {"--length": "--length-km"}
SHORT = {"-V": "--version", "-h": "--help", "-v": "--verbose", "-q": "--quiet"}
COMMANDS: dict[tuple[str, ...], tuple[str, str]] = {
    ("tc", "faa"): ("Compute a time.", "Oblicz czas."),
    ("data", "write"): ("Write a file.", "Zapisz plik."),
    ("config", "show"): ("Show the settings.", "Pokaż ustawienia."),
}
EXAMPLE = {
    ("tc", "faa"): "toy tc faa --length-km 2.5",
    ("data", "write"): "toy data write --output a.txt",
    ("config", "show"): "toy config show",
}


def warn(old: list[str]) -> None:
    for name in old:
        if BROKEN != "silent_alias":
            line = f"„{name}” to dawna nazwa: użyj „{OLD[name]}”; usunie ją 0.3.0."
            print(f"Ostrzeżenie (deprecated): {line}", file=sys.stderr)


def fail(code: str, exit_code: int, reason: str, message: str, **more: Any) -> NoReturn:
    shown = f"Błąd: {message}" if BROKEN == "english_error" else f"Błąd ({reason})"
    print(shown, file=sys.stderr)
    document = {
        "schema": "toy-error/1",
        "code": code,
        "title": "Error",
        "message": message,
        "details": {"reason": reason, **more},
        "exit_code": exit_code,
    }
    separators = (", ", ": ") if BROKEN == "loose_error" else (",", ":")
    print(json.dumps(document, separators=separators), file=sys.stderr)
    raise SystemExit(exit_code)


def usage(level: tuple[str, ...], polish: bool) -> None:
    summary = COMMANDS.get(level, ("A toy.", "Zabawka."))[polish]
    lines = [summary, ""]
    if level == ("tc", "faa"):
        lines += ["  --length-km KM", "  --length: deprecated, use --length-km", ""]
    lines += ["Przykłady:" if polish else "Examples:"]
    lines += [
        f"  {line}" for key, line in EXAMPLE.items() if key[: len(level)] == level
    ]
    if BROKEN == "help_without_examples":
        lines = lines[:1]
    print("\n".join(lines))


def main(words: list[str]) -> int:
    machine = "--json" in words
    if BROKEN == "json_after_only":
        machine = "--json" in words[2:]
    polish = True
    general: set[str] = set()
    rest: list[str] = []
    old: list[str] = []
    given: dict[str, str] = {}
    unknown = None
    queue = list(words)
    while queue:
        word = queue.pop(0)
        if word == "--lang":
            polish = queue.pop(0) == "pl"
        elif word in ("--json", "--verbose", "--quiet", "--version", "--help"):
            general.add(word)
        elif word in SHORT and not (BROKEN == "no_short_log_flags" and word in "-v-q"):
            general.add(SHORT[word])
        elif word in SWITCHES:
            given[word] = ""
        elif word in VALUES | OLD.keys() or (
            BROKEN == "short_flag" and word == "--length-k"
        ):
            if word in OLD:
                old.append(word)
            flag = OLD.get(word, "--length-km" if word == "--length-k" else word)
            value = queue.pop(0)
            if flag in given and BROKEN != "last_wins":
                fail("validation_error", 2, "repeated_option", f"{flag} twice")
            if word in OLD and BROKEN == "alias_other_unit":
                value = str(float(value) * 1000)
            given[flag] = value
        elif word.startswith("-"):
            unknown = unknown or word
        else:
            rest.append(word)
    warn(old)
    level = tuple(rest)
    if "--version" in general:
        print("toy 0.2.0")
        return 0
    if unknown:
        fail(
            "validation_error",
            2,
            "unknown_option",
            f"Unknown option {unknown}",
            option=unknown.lstrip("-").replace("-", "_"),
            flag=unknown,
        )
    groups = {command[0] for command in COMMANDS}
    if level and level not in COMMANDS and not (len(level) == 1 and level[0] in groups):
        code, number = (
            ("not_found", 3) if BROKEN == "exit_3" else ("validation_error", 2)
        )
        fail(code, number, "unknown_command", f"Unknown command {' '.join(level)}")
    if not level or "--help" in general:
        usage(level, polish)
        return 0
    if {"--verbose", "--quiet"} <= general:
        fail("validation_error", 2, "not_allowed", "--verbose with --quiet")
    shared = "info" if BROKEN == "own_log_level_alone" else "NOGAT_LOG_LEVEL"
    for name in ("TOY_LOG_LEVEL", shared):
        if os.environ.get(name, "info") != "info":
            fail("validation_error", 2, "not_allowed", name)
    if "--bbox" in given and "--crs" not in given and BROKEN != "box_without_crs":
        fail("validation_error", 2, "missing_option", "--bbox needs --crs")
    if "--input-file" in given and not Path(given["--input-file"]).is_file():
        fail("not_found", 3, "path_missing", "No such file")
    result: dict[str, Any] = {"length_km": given.get("--length-km")}
    if level == ("data", "write"):
        if "--check" not in given:
            Path(given["--output"]).write_text("toy", encoding="utf-8")
        elif BROKEN == "plan_writes":
            Path("plan.json").write_text("{}", encoding="utf-8")
        elif BROKEN == "plan_deletes":
            Path("a.csv").unlink()
        elif BROKEN == "plan_changes_settings":
            Path(os.environ["NOGAT_CONFIG"]).write_text("[toy]", encoding="utf-8")
    if level == ("config", "show"):
        result = {
            "schema": "toy-config/1",
            "config_file": {"path": "nogat.toml", "exists": True},
            "settings": [
                {"key": "lang", "value": "pl", "source": "default", "name": None}
            ],
            "credentials": [],
            "store": None,
        }
        if BROKEN == "settings_by_name":
            result["settings"] = {"lang": {"value": "pl"}}
    if not machine:
        dumb = BROKEN == "colour_when_dumb" and os.environ.get("TERM") == "dumb"
        coloured = BROKEN == "colour" or (dumb and sys.stdout.isatty())
        print("\x1b[1mok\x1b[0m" if coloured else "ok")
        if BROKEN == "english_notice":
            print("\n".join(f"{n} is deprecated: use {OLD[n]}" for n in old))
        return 0
    notices = [
        {
            "level": "warning",
            "code": "deprecated",
            "message": f"{name} is deprecated: use {OLD[name]}",
        }
        for name in old
        if BROKEN != "silent_alias"
    ]
    envelope = {
        "schema": "toy-result/1",
        "check": "--check" in given,
        "status": "ok",
        "result": result,
        "notices": notices,
    }
    indent = 2 if BROKEN == "indented" else None
    print(json.dumps(envelope, indent=indent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
