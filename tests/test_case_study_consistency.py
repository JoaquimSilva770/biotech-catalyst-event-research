import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import pytest

from biotech_catalyst.checklist_scoring import CHECKLIST_ITEMS, score_catalyst

ROOT = Path(__file__).resolve().parents[1]


def run_notebook(name, monkeypatch):
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(plt, "show", lambda: None)
    monkeypatch.setattr("IPython.display.display", lambda *args, **kwargs: None)
    notebook = json.loads((ROOT / "notebooks" / name).read_text())
    namespace = {}
    try:
        with pd.option_context("display.max_columns", 20, "display.width", 80):
            for index, cell in enumerate(notebook["cells"]):
                if cell["cell_type"] == "code":
                    code = compile("".join(cell["source"]), f"{name}:cell-{index}", "exec")
                    exec(code, namespace)
    finally:
        plt.close("all")
    return namespace


def test_case_data_preserves_reported_probability_and_missing_scores():
    case = pd.read_csv(ROOT / "data" / "cytokinetics_case_study.csv").iloc[0]

    assert case["model_probability"] == pytest.approx(0.90)
    assert case["deck_market_implied_probability"] == pytest.approx(0.6037)
    assert case["deck_probability_gap"] == pytest.approx(0.2963)
    assert case[list(CHECKLIST_ITEMS)].isna().all()
    with pytest.raises(ValueError, match="checklist scores"):
        score_catalyst(case[list(CHECKLIST_ITEMS)].to_dict())


def test_case_chart_and_valuation_use_the_same_reported_probability(monkeypatch):
    result = run_notebook("02_probability_gap_case_study.ipynb", monkeypatch)
    implied = (60.32 - 43.77) / (71.19 - 43.77)
    expected_value = 0.90 * 71.19 + 0.10 * 43.77

    assert result["presentation_probability"] == pytest.approx(0.90)
    assert result["implied_probability"] == pytest.approx(implied)
    assert result["gap"] == pytest.approx(0.90 - implied)
    assert result["expected_catalyst_value"] == pytest.approx(expected_value)
    assert result["expected_return"] == pytest.approx(expected_value / 60.32 - 1)
    assert result["probabilities"]["probability"].tolist() == pytest.approx([implied, 0.90])

    reconciliation = result["probability_reconciliation"]
    assert reconciliation["presentation"].tolist() == pytest.approx([0.6037, 0.90, 0.2963])
    assert reconciliation["recalculated"].tolist() == pytest.approx([implied, 0.90, 0.90 - implied])
    sensitivity = result["checklist_sensitivity"].set_index("illustrative_total_score")
    assert sensitivity.loc[6, "illustrative_probability"] == pytest.approx(1.0)
    assert sensitivity.loc[8, "illustrative_probability"] == pytest.approx(0.90)
    assert result["presentation_probability"] != sensitivity.loc[6, "illustrative_probability"]


def test_case_sizing_diagnostic_keeps_the_reported_probability(monkeypatch):
    result = run_notebook("03_position_sizing_sanity_checks.ipynb", monkeypatch)
    approval_return = 71.19 / 60.32 - 1
    failure_return = 43.77 / 60.32 - 1
    expected_fraction = (0.90 * approval_return + 0.10 * failure_return) / (
        approval_return * abs(failure_return)
    )

    assert result["presentation_probability"] == pytest.approx(0.90)
    assert result["kelly_fraction"] == pytest.approx(expected_fraction)
