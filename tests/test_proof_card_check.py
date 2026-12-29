"""Tests for scripts/proof_card_check.py. Plain asserts, standard library only.

The good card is the JSON block in references/worked-example.md, so the example and the checker check each other.
"""
import copy
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "positioning-strategist-agent"
SCRIPT = SKILL / "scripts" / "proof_card_check.py"
_spec = importlib.util.spec_from_file_location("proof_card_check", SCRIPT)
pcc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pcc)

_example = (SKILL / "references" / "worked-example.md").read_text(encoding="utf-8")
GOOD = json.loads(re.search(r"```json\n(.*?)\n```", _example, re.S).group(1))


def rules(doc, **kw):
    return [f["rule"] for f in pcc.check_card(doc, **kw)]


def test_worked_example_has_no_findings():
    assert pcc.check_card(GOOD) == []


def test_empty_card_reports_without_crashing():
    found = rules({})
    assert "thin-win-file" in found and "missing" in found


def test_thin_win_file():
    s = copy.deepcopy(GOOD)
    s["deals"] = s["deals"][:5]
    assert "thin-win-file" in rules(s)
    assert "thin-win-file" not in rules(s, min_deals=5)


def test_loss_needs_reason():
    s = copy.deepcopy(GOOD)
    del s["deals"][2]["loss_reason"]
    assert "missing-loss_reason" in rules(s)


def test_lead_must_follow_pick_rules():
    s = copy.deepcopy(GOOD)
    s["lead_cluster"] = "Spoiled load"
    s["card"]["trigger"] = s["clusters"][2]["trigger"]
    assert "lead-not-by-rules" in rules(s)


def test_reach_gate_blocks_a_cluster():
    s = copy.deepcopy(GOOD)
    s["clusters"][0]["reachable_accounts"] = 20
    assert "lead-not-by-rules" in rules(s)
    assert pcc.lead_by_rules(s["clusters"], 50) == "Second site"


def test_tie_goes_to_costliest_old_routine():
    a = {"name": "A", "wins": 3, "losses": 1, "median_days": 20, "reachable_accounts": 80, "old_routine_cost": 100}
    b = dict(a, name="B", old_routine_cost=900)
    assert pcc.lead_by_rules([a, b], 50) == "B"


def test_said_proof_never_public():
    s = copy.deepcopy(GOOD)
    s["card"]["proof_grade"] = "said"
    s["proof"] = "our fines stopped"
    assert "said-in-public" in rules(s)


def test_proof_must_be_in_ledger():
    s = copy.deepcopy(GOOD)
    s["proof"] = "wait time drops a lot"
    assert "not-in-ledger" in rules(s)


def test_swap_test_failure():
    s = copy.deepcopy(GOOD)
    s["swap_test"]["old_routine"] = True
    assert "swap-fails" in rules(s)


def test_promise_needs_buyer_unit():
    s = copy.deepcopy(GOOD)
    s["card"]["promise"] = "makes the dock calmer"
    assert "unit-missing" in rules(s)


def test_shelf_needs_sources_or_plain_phrase():
    s = copy.deepcopy(GOOD)
    s["shelf"]["sources"] = ["site search logs"]
    assert "shelf-unsourced" in rules(s)
    s["shelf"]["plain_noun_phrase"] = True
    assert "shelf-unsourced" not in rules(s)


def test_depth_rule():
    assert pcc.depth_from(False, True, True) == "teach"
    assert pcc.depth_from(True, False, True) == "show"
    assert pcc.depth_from(True, True, False) == "show"
    assert pcc.depth_from(True, True, True) == "prove"
    s = copy.deepcopy(GOOD)
    s["card"]["depth"] = "prove"
    assert "depth-mismatch" in rules(s)


def test_turn_away_must_rest_on_losses():
    s = copy.deepcopy(GOOD)
    s["turn_away_from"] = ["D1"]
    assert "not-lost" in rules(s)
    s["turn_away_from"] = []
    assert "turn-away-unsupported" in rules(s)


def test_field_order():
    s = copy.deepcopy(GOOD)
    card = s["card"]
    s["card"] = {"people": card["people"], **{k: v for k, v in card.items() if k != "people"}}
    assert "field-order" in rules(s)


def test_statement_template_and_length():
    s = copy.deepcopy(GOOD)
    s["statement"] = s["statement"].replace(" Not for", " Skip")
    assert "template" in rules(s)
    assert "too-long" in rules(GOOD, statement_max=20)


def test_reader_scores():
    s = copy.deepcopy(GOOD)
    s["reviews"] = [{"reader": "a", "scores": {"promise": 5}}, {"reader": "b", "scores": {"promise": 2}}]
    assert "review-gap" in rules(s)
    s["reviews"][0]["scores"]["promise"] = 7
    assert "score-range" in rules(s)
    assert "score-range" not in rules(s, scale_max=7)


def test_cli_exit_codes():
    with tempfile.TemporaryDirectory() as d:
        good = pathlib.Path(d) / "good.json"
        good.write_text(json.dumps(GOOD), encoding="utf-8")
        bad = pathlib.Path(d) / "bad.json"
        bad.write_text("{not json", encoding="utf-8")
        run = lambda p: subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), "--json"],
                                       capture_output=True, text=True)
        assert run(good).returncode == 0
        assert run(bad).returncode == 2
        s = copy.deepcopy(GOOD)
        s["turn_away_from"] = []
        good.write_text(json.dumps(s), encoding="utf-8")
        r = run(good)
        assert r.returncode == 1 and json.loads(r.stdout)[0]["rule"] == "turn-away-unsupported"
