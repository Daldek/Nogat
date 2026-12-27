"""The tables of provider lines of DEV §20 (DEV-20.4, ECO-087, ECO-100).

Producers order the lines of a product by the column Order of the table of
provider lines and name each line by its code, so the orders run from 1
without a gap or a repeat, a code names one line, a row has a processed
code exactly when it has a processed text, and a short form shortens a line
of the table. L filled for a CAMELS-PL release is the citation its data
description asks for, as DEV §20 quotes it for 2.1.0.
"""

from __future__ import annotations

import re

from provider_lines import CODES, LINES, NONE, ROWS, SHORT_FORMS, STANDARD

# CAMELS-PL 2.1.0's data description, „2 Citation”, byte for byte.
CAMELS_PL_2_1_0 = {
    "authors": "Brzezińska, W., Marcinkowski, P., Dolich, A., Perz, A. E., "
    "Maharjan, A., Piniewski, M., Kardel, I., Loritz, R., & Wrzesiński, D.",
    "year": "2026",
    "title": "CAMELS-PL: hydro-meteorological time series and landscape "
    "attributes for 869 catchments in Poland",
    "version": "2.1.0",
    "doi": "10.5281/zenodo.23275336",
}
CITATION = (
    f"{CAMELS_PL_2_1_0['authors']} (2026). {CAMELS_PL_2_1_0['title']} "
    "(Version 2.1.0) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.23275336"
)
CC_BY = "licencja CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)"


def test_the_rows_run_in_their_order_from_1_without_a_gap() -> None:
    assert ROWS
    assert [row.order for row in ROWS] == list(range(1, len(ROWS) + 1))


def test_a_code_names_one_line() -> None:
    assert len(CODES) == len(set(CODES))


def test_a_row_has_a_processed_code_exactly_with_a_processed_text() -> None:
    for row in ROWS:
        assert (len(row.codes) == 2) == (row.processed != NONE), row.codes


def test_a_short_form_shortens_a_text_of_the_table() -> None:
    rows = {row.codes for row in ROWS}
    texts = {row.codes[0] for row in ROWS}
    for _, of in SHORT_FORMS.values():
        assert of in rows if len(of) == 2 else of[0] in texts


def test_a_file_as_published_and_processed_data_differ_in_the_last_clause_only() -> (
    None
):
    """DEV-20.18: one line replaces the other, so the values and the rest stay."""
    for unchanged, processed, publisher in (("GO", "G", "GUGiK"), ("ZO", "Z", "ČÚZK")):
        rest, clause = LINES[unchanged].rsplit("; ", 1)
        assert clause == f"pliki w postaci opublikowanej przez {publisher}, bez zmian"
        assert LINES[processed] == f"{rest}; dane przetworzone"


def test_l_filled_for_a_release_is_its_requested_citation_as_dev_20_quotes() -> None:
    filled = LINES["L"]
    for field, value in CAMELS_PL_2_1_0.items():
        filled = filled.replace(f"`<{field}>`", value)
    assert filled == f"Źródło danych: {CITATION}, {CC_BY}"
    quoted = re.search(r"For release 2\.1\.0, L reads:\s+„(?P<line>[^”]+)”", STANDARD)
    assert quoted is not None
    assert " ".join(quoted["line"].split()) == filled
