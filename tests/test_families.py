import json
import torch
from stethoshift import wavestudy as w


def test_family_roles():
    fixed = {}
    for family, k in [("A", 4), ("B", 4), ("B", 10), ("C", 4), ("D", 10)]:
        for fold, r, y in w.splits(
            dict(w.config("WAVE_REHEARSAL"), family=family, k=k)
        ):
            protected = {s: v for s, v in r.items() if v in ("locked", "test")}
            assert fixed.setdefault(fold, protected) == protected
            assert sum(v == "adapt" for v in r.values()) == (
                {"B": k + 2, "D": k}.get(family, 0)
            )
            if family == "A":
                assert set(r.values()) == {"locked", "test", "validation", "head"}
            if family == "C":
                assert (
                    list(r.values()).count("ood") == 6
                    and list(r.values()).count("cal") == 16
                )


def test_family_exec(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(w.subprocess, "check_output", lambda *a, **kw: "test")
    torch.set_num_threads(2)
    for family in "ABC":
        c = dict(
            w.config("WAVE_SMOKE"),
            family=family,
            models=["MFCC", "TinyCNN"] if family == "A" else ["MFCC"],
            research_training=True,
            epochs=2,
            draws=2,
            ood=3,
            sites=1,
            positions=2,
        )
        result = w.run(c)
        path = tmp_path / "results" / ("SYNTHETIC-" + result["run"])

        def read(k, path=path):
            return json.loads((path / (k + ".json")).read_text())

        budgets = read("budgets")
        if family == "A":
            assert "TinyCNN-full/42/common/native" in read("metrics")["methods"]
            assert all(t["unique_target_labels"] == 0 for t in budgets)
            for trace in read("folds"):
                if trace["history"]:
                    coverage = trace["history"][-1]["coverage"]
                    assert all(
                        v["windows"] == 3 and v["recordings"] == 2
                        for v in coverage.values()
                    )
        if family == "B":
            assert read("draws")
            selected = [t for t in budgets if t["method"] == "A6" and t["fold"] == 0]
            assert len({t["selection_hash"] for t in selected}) == 2 and all(
                t["unique_target_labels"] == 4 for t in selected
            )
        if family == "C":
            assert all(
                t["ood_diagnostics"]["mahalanobis"]["rank"] == 3
                and t["calibration_thresholds"] == ["infinite"] * 2
                for t in budgets
            )
