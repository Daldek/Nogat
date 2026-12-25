"""The behaviour checks of nogat_cli.py on a program that keeps them, and breaks one."""

import json
import sys
from dataclasses import replace
from pathlib import Path, PureWindowsPath
from typing import Any

import nogat_cli
import pytest
from nogat_cli import CHECKS, OldName, Program, problems

TOY = Path(__file__).resolve().parents[1] / "cli_toy.py"
PROGRAM = Program(
    tool="toy",
    argv=(sys.executable, str(TOY)),
    call=("tc", "faa", "--length-km", "2.5", "--input-file", "a.csv"),
    single=("--length-km", "2.5"),
    write=("data", "write", "--output", "b.txt"),
    missing_file=("tc", "faa", "--input-file", "none.csv"),
    box=("tc", "faa", "--bbox", "1,2,3,4"),
    old_names=(OldName(("tc", "faa", "--length", "2.5"), "--length", "--length-km"),),
    files={"a.csv": "1\n"},
)


@pytest.mark.parametrize("check", CHECKS)
def test_a_program_that_keeps_the_convention_passes(check: str) -> None:
    assert problems(PROGRAM, check) == []


@pytest.mark.parametrize(
    ("broken", "failing"),
    [
        ("indented", {"json", "old_names", "plan", "settings"}),
        ("json_after_only", {"general_flags"}),
        ("loose_error", {"unknown_command", "unknown_option", "short_flag"}),
        ("exit_3", {"unknown_command"}),
        ("short_flag", {"short_flag"}),
        ("last_wins", {"repeated_option"}),
        ("help_without_examples", {"help", "old_names"}),
        ("silent_alias", {"old_names"}),
        ("plan_writes", {"plan"}),
        ("settings_by_name", {"settings"}),
        ("colour", {"colour"}),
        ("alias_other_unit", {"old_names"}),
        ("no_short_log_flags", {"log_flags"}),
        ("plan_deletes", {"plan"}),
        ("plan_changes_settings", {"plan"}),
        ("english_error", {"language"}),
        ("english_notice", {"language"}),
        ("colour_when_dumb", {"colour"}),
        ("own_log_level_alone", {"log_level"}),
        ("box_without_crs", {"box"}),
    ],
)
def test_a_program_that_breaks_a_rule_fails_its_check(
    broken: str, failing: set[str]
) -> None:
    program = replace(PROGRAM, environment={"CLI_TOY_BREAK": broken})
    found = {check for check in CHECKS if problems(program, check)}
    assert failing <= found
    if len(failing) == 1:
        assert found == failing


def test_a_program_names_a_flag_of_its_call_and_known_checks() -> None:
    with pytest.raises(ValueError, match="no flag and value"):
        replace(PROGRAM, single=("--slope", "1"))
    with pytest.raises(ValueError, match="no check"):
        replace(PROGRAM, waits={"jsn": "until 4.0.0"})


@pytest.mark.parametrize(
    ("member", "check"),
    [("write", "plan"), ("missing_file", "missing_file"), ("box", "box")],
)
def test_a_call_left_out_is_a_problem_of_its_check(member: str, check: str) -> None:
    left_out: dict[str, Any] = {member: None}
    program = replace(PROGRAM, **left_out)
    (problem,) = problems(program, check)
    assert "waits" in problem


def test_the_call_by_the_new_name_follows_or_is_given() -> None:
    old = OldName(("store", "entries", "--root", "r"), "store entries", "store list")
    assert old.by_new_name == ("store", "list", "--root", "r")
    given = OldName(("--first-year", "1991"), "--first-year", "--years", ("--years",))
    assert given.by_new_name == ("--years",)
    with pytest.raises(ValueError, match="name the current one"):
        OldName(("a",), "--b", "--c").by_new_name  # noqa: B018


def test_two_runs_compare_whichever_separator_their_paths_have() -> None:
    class Place(PureWindowsPath):
        def resolve(self) -> PureWindowsPath:
            return self

    def shown(place: Place) -> str:
        escaped = json.dumps(str(place))
        text = f"{place} {place.as_posix()}/a.csv {escaped}"
        return nogat_cli._placeless(text, place)  # type: ignore[arg-type]

    texts = {shown(Place(rf"C:\Temp\nogat-cli-{n}")) for n in (1, 2)}
    assert texts == {'<scratch> <scratch>/a.csv "<scratch>"'}
