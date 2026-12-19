"""Local display of generated data only."""

import json

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.metrics import roc_curve, precision_recall_curve
from sklearn.calibration import calibration_curve
from . import ROOT
from .showcase import load


def demo_view():
    st.caption(
        "File simulation · No handset measurements · Protected experiments disabled"
    )
    try:
        v = load()
        r = v["summary"]
        details = v["details"]
        metrics = pd.DataFrame(r["metrics"]).T
        truth = v["truth"]
        if len(truth) != 24 or len(details) != 3 or len(metrics) != 6:
            raise ValueError
    except (KeyError, OSError, TypeError, ValueError):
        st.info("Demo unavailable. Regenerate locally with three.cmd demo.")
        return
    a, b, c = st.columns(3)
    a.metric("Simulated clocks", len(details))
    b.metric("Aligned sample", "5 seconds")
    c.metric("Separate test clips", len(truth))
    st.caption(
        "One generated source, three independent clock simulations. Comparator A is coloured. C uses a simulated coupled response."
    )
    signals, performance, effects = st.tabs(
        ["Timing & signal", "Classification & reliability", "Paired correction"]
    )
    with signals:
        st.dataframe(pd.DataFrame(r["devices"]).T.astype(str))
        st.caption(
            "Signed errors against injected marker offsets and drift. Silent control rejected · "
            + r["failed_control"]
        )
        trace = pd.DataFrame({k: v["trace"] for k, v in details.items()})
        trace.index = trace.index / 4
        st.line_chart(
            trace, x_label="Time since aligned payload start (ms)", y_label="Amplitude"
        )
        db = pd.DataFrame(
            {
                k: {round(t["center"], 2): t["relative"] for t in v["thirds"]}
                for k, v in details.items()
            }
        )
        st.line_chart(db, x_label="Frequency (Hz)", y_label="Relative dB")
        st.download_button(
            "Export relative responses", db.to_csv(), "synthetic-response.csv"
        )
        for col, (key, z) in zip(st.columns(3), details.items()):
            x = np.asarray(z["mel"])
            col.caption(f"{key} · aligned clip P(1) {z['probability']:.3f}")
            col.image(np.flipud((x - x.min()) / max(1e-9, np.ptp(x))), clamp=True)
        st.caption(
            "Log mel · 5 s · low frequencies below · each panel scaled independently. These are demonstration probabilities only."
        )
    with performance:
        st.write(
            "MFCC logistic regression · generator seed 891 · 32 training clips · synthetic class 1 has extra modulated noise. Separate 24-clip response simulation without recorder clocks. EQ uses an independent sweep. Skill compares with training prevalence 0.5."
        )
        st.dataframe(metrics.round(4))
        arm = st.selectbox("Simulated channel", list(metrics.index))
        q = np.array(v["prob"][arm])
        left, right = st.columns(2)
        hist = pd.DataFrame(
            {
                f"Class {j}": np.histogram(
                    q[np.asarray(truth) == j], bins=np.linspace(0, 1, 11)
                )[0]
                for j in [0, 1]
            },
            index=np.arange(1, 11) / 10,
        )
        left.bar_chart(hist, x_label="Upper bin edge", y_label="Clips")
        obs, pred = calibration_curve(truth, q, n_bins=5, strategy="uniform")
        right.line_chart(
            pd.DataFrame({"observed": obs, "ideal": pred}, index=pred),
            x_label="Mean prediction",
            y_label="Observed fraction",
        )
        fp, tp, _ = roc_curve(truth, q)
        pr, re, _ = precision_recall_curve(truth, q)
        import altair as alt

        for col, x, y, name, target in [
            (left, fp, tp, "False positive rate", "True positive rate"),
            (right, re, pr, "Recall", "Precision"),
        ]:
            df = pd.DataFrame({name: x, target: y, "point": range(len(x))})
            col.altair_chart(
                alt.Chart(df)
                .mark_line(point=True)
                .encode(x=name, y=target, order="point"),
                width="stretch",
            )
        st.caption(
            f"Mean confidence {np.maximum(q, 1 - q).mean():.3f}. No calibrated rejection rule for these clips. See experiment history for independent uncertainty runs."
        )
        st.download_button(
            "Export synthetic summary",
            json.dumps(r, indent=2),
            "synthetic-summary.json",
        )
    with effects:
        st.subheader("When better probabilities change the wrong decisions")
        try:
            z = json.loads((ROOT / "examples/synthetic/paired806.json").read_text())
        except (OSError, ValueError):
            st.info("Paired evidence unavailable")
            return
        st.write(
            "Separate development simulation · seed 806 · 49 matched subjects. All 43 switches moved from 0 to 1. Equalisation corrected 30 errors and introduced 13. No target labels fitted."
        )
        st.dataframe(
            pd.DataFrame(z["arms"], index=["Before", "Equalised"]).drop(
                columns="confusion"
            )
        )
        st.caption(
            "The ten inspected seeds include three deteriorations. This realization contributes about 44% of the net gain."
        )


def acquisition_view():
    from .crossover import schedule, PROFILES

    st.subheader("Proposed registry and event coverage")
    st.caption(
        "File preparation only. No hardware connected. Device settings, clearance and the calibration band are pending."
    )
    profile = st.radio("Prospective profile", PROFILES, index=2, horizontal=True)
    events = schedule(profile)
    registry = json.loads((ROOT / "configs/phones.json").read_text())["devices"]
    slots = []
    for e in events:
        for d, fields in e["slots"].items():
            model = registry.get(d, {}).get("model", "?")
            slots.append(
                dict(
                    event=e["id"],
                    block=e["block"],
                    condition=e["condition"],
                    device=d,
                    proposal=model if model != "?" else "Pending",
                    **fields,
                )
            )
    st.write(f"{len(events)} events | {len(slots)} required files | seed 83")
    df = pd.DataFrame(slots)
    st.dataframe(df, hide_index=True)
    st.download_button(
        "Save proposed schedule", df.to_csv(index=False), "proposed-" + profile + ".csv"
    )
    if profile != "calibration":
        return
    try:
        r = json.loads((ROOT / "examples/synthetic/crossover8c.json").read_text())
        if (
            r["schema"] != 3
            or r["acquisition"] != "MOCK_SYNTHETIC_FILE"
            or r["population"] != "SYNTHETIC"
        ):
            raise ValueError
        st.write(
            f"Mock rehearsal only | {r['qualified_events']} qualified events | {r['missing']} missing files | {len(r['issues'])} issues"
        )
        st.dataframe(
            pd.DataFrame(
                {
                    "Mock files": r["measurements"],
                    "Remount blocks": r["independent_mounts"],
                }
            )
        )
        st.caption(
            "Each comparator observation counts once per event. Four observations at one fixed mount do not count as four independent placements."
        )
    except (KeyError, TypeError, ValueError, OSError):
        st.info("Mock coverage unavailable. Physical evidence disabled in this view.")
