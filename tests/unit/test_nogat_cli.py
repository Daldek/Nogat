"""The behaviour checks of nogat_cli.py on a program that keeps them, and breaks one."""

import sys
from dataclasses import replace
from pathlib import Path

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
