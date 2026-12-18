"""Validated, synthetic-only readers for three artifact generations."""

import json
import hashlib
from pathlib import Path
from . import stats


def read(folder):
    legacy = (folder / "run.json").is_file()
    r = json.loads((folder / ("run.json" if legacy else "registry.json")).read_text())
    if (
        r["population"] != "SYNTHETIC"
        or r["status"] != "complete"
        or folder.name.startswith("SYNTHETIC-e1e89fa1")
    ):
        raise ValueError("Unsupported, invalidated or incomplete run")
    version = r.get("schema", 1 if legacy else 2)
    if version not in ((1,) if legacy else (2, 3, 4, 5)):
        raise ValueError("Unknown schema")
    if not legacy:

        def verified(name):
            b = (folder / name).read_bytes()
            if hashlib.sha256(b).hexdigest() != r["outputs"][name]:
                raise ValueError("Summary checksum mismatch")
            return json.loads(b)

        metrics = verified("metrics.json")
        if metrics["population"] != "SYNTHETIC":
            raise ValueError("Population mismatch")
        r["metrics"] = metrics["methods"]
        r["budget_summary"] = {}
        if "budgets.json" in r["outputs"]:
            for row in verified("budgets.json"):
                for u in row.get("ood_diagnostics", {}).values():
                    if u["rank"] == u["n"]:
                        r["ood_maxima"] = sorted(
                            set(r.get("ood_maxima", [])) | {u["n"]}
                        )
                k = row["series"]
                info = r["budget_summary"].setdefault(k, dict(folds=0))
                info["folds"] += 1
                for field in ("source", "unique_target_labels", "cal", "validation"):
                    low, high = info.get(field, (row[field], row[field]))
                    info[field] = [min(low, row[field]), max(high, row[field])]
        if "ood.json" in r["outputs"]:
            r["ood_maxima"] = sorted(
                {
                    x["n"]
                    for x in verified("ood.json")
                    if x.get("resolution", {}).get("rank") == x["n"]
                }
            )
        if version == 5:
            if r["configuration"].get("matrix") != 2:
                raise ValueError("Matrix version mismatch")
            r["conditions"] = verified("conditions.json")
        if version in (4, 5) and r["acquisition"] != "DIGITAL_SYNTHETIC":
            raise ValueError("Unexpected acquisition")
        if version == 2 and any("system" not in m for m in r["metrics"].values()):
            predictions = verified("predictions.json")
            for k, m in r["metrics"].items():
                y, p = zip(*predictions[k].values())
                m["system"] = stats.metrics(y, p, [m["threshold"]] * 2)["system"]
    r["schema"] = version
    if not isinstance(r["metrics"], dict) or not r["metrics"]:
        raise ValueError("Missing metrics")
    for field in ("commit", "seed", "runtime", "timestamp"):
        if field not in r:
            raise ValueError("Missing provenance")
    if not isinstance(r["runtime"], (float, int)):
        raise ValueError("Invalid runtime")
    for m in r["metrics"].values():
        if (
            not isinstance(m, dict)
            or not {
                "n",
                "risk",
                "auroc",
                "coverage",
                "acceptance",
                "selective_error",
                "ap",
                "brier",
                "ece",
            }
            <= m.keys()
            or not isinstance(m["risk"], list)
        ):
            raise ValueError("Bad metric schema")
    return r


def discover(base=Path("results")):
    runs = {}
    issues = []
    for folder in base.glob("*"):
        if not folder.is_dir():
            continue
        try:
            r = read(folder)
            key = f"{r['timestamp']} | v{r['schema']} | {r.get('profile', r.get('fixture', 'legacy'))} | {folder.name[-8:]}"
            runs[key] = r
        except (ValueError, TypeError, KeyError, OSError, AttributeError) as ex:
            issues.append(f"{folder.name}: {type(ex).__name__}")
    return runs, issues
