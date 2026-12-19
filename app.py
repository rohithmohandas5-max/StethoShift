import io
from stethoshift.views import demo_view, acquisition_view
from stethoshift.reports import discover
import streamlit as st
from stethoshift.audio import decode, windows, logmel
import numpy as np

st.set_page_config(page_title="StethoShift", layout="wide")
st.title("StethoShift")
st.caption("Paired acoustic replay · Research prototype · No clinical use")

st.warning("SYNTHETIC RESEARCH DEMONSTRATION | NO CLINICAL VALIDATION")
demo, plan, tab, upload = st.tabs(
    ["Three phones", "Acquisition plan", "Experiment history", "Technical quality"]
)
with demo:
    demo_view()
with plan:
    acquisition_view()
with tab:
    st.warning("SYNTHETIC | Software checks only. No clinical inference.")
    runs, issues = discover()
    if issues:
        st.caption("Skipped invalid or incomplete runs | " + ", ".join(issues))
    if runs:
        r = runs[st.selectbox("Run", sorted(runs, reverse=True))]
        st.caption(f"Commit {r['commit']} · Seed {r['seed']} · {r['runtime']:.2f} s")
        names = list(r["metrics"])
        st.caption(
            f"{r.get('backend', 'legacy')} | {r.get('acquisition', 'synthetic simulation')} | Seeds {r.get('seeds', [r['seed']])} | {r.get('identity', r.get('config_hash', ''))}"
        )
        if r.get("schema") == 5:
            st.caption(
                "Paired bandwidth matrix v2 | -full model suffix denotes full training. Other models use common training."
            )
            st.dataframe([dict(condition=k, **v) for k, v in r["conditions"].items()])
        if r.get("schema") in (4, 5):
            config = r["configuration"]
            st.caption(
                f"Waveform family {config.get('family', 'D')} | {config.get('missingness', 'STRICT_COMPLETE')} | Inner subject validation {config.get('research_training', False)}"
            )
        budgets = r.get("budget_summary", {})
        if budgets:
            with st.expander(
                "Training and total target labels per fold, minimum and maximum"
            ):
                st.dataframe([dict(series=k, **v) for k, v in budgets.items()])
            if any(0 < v["cal"][0] < 9 for v in budgets.values()):
                st.warning(
                    "Some calibration samples have fewer than nine subjects. At alpha 0.10 the ordinary marginal threshold is infinite."
                )
        if r.get("ood_maxima"):
            st.warning(
                f"OOD uses the observed maximum at sample sizes {r['ood_maxima']}. Exploratory only."
            )
        failures = []
        for k in names:
            disease = r["metrics"][k].get("system", {}).get("disease", {})
            if disease.get("attempts") and disease.get("accepted") == 0:
                failures.append(k)
        if failures:
            st.error(
                f"{', '.join(failures[:3])} accepted zero diseased subjects. Selective error alone hides this failure. Affected series {len(failures)}."
            )
        st.dataframe(
            [
                dict(
                    model=k,
                    within_auc=r["metrics"][k].get("ranking", {}).get("within"),
                    pooled_score_auc=r["metrics"][k]
                    .get("ranking", {})
                    .get("pooled", {})
                    .get("auroc"),
                    **{
                        f: r["metrics"][k].get("flow", {}).get(f)
                        for f in (
                            "missing",
                            "unavailable",
                            "quality_failures",
                            "attempts",
                            "eligible",
                        )
                    },
                    normal_acceptance=r["metrics"][k]
                    .get("system", {})
                    .get("normal", {})
                    .get("acceptance"),
                    disease_acceptance=r["metrics"][k]
                    .get("system", {})
                    .get("disease", {})
                    .get("acceptance"),
                    system_acceptance=r["metrics"][k]
                    .get("system", {})
                    .get("acceptance"),
                    **{
                        f: r["metrics"][k][f]
                        for f in [
                            "n",
                            "auroc",
                            "ap",
                            "brier",
                            "ece",
                            "coverage",
                            "acceptance",
                            "selective_error",
                        ]
                    },
                )
                for k in names
            ]
        )
        st.subheader("Retrospective error by accepted count")
        if any(r["metrics"][k]["risk"] for k in names):
            import pandas as pd

            st.line_chart(
                pd.DataFrame(
                    {k: pd.Series(r["metrics"][k]["risk"], dtype=float) for k in names}
                )
            )
        st.write(
            "System acceptance includes gates. Family A answers every quality pass. Family C coverage precedes OOD gating. Curves rank by distance from 0.5."
        )
    else:
        st.info("Run run.cmd smoke to create a synthetic experiment.")
with upload:
    st.write(
        "Single recording · No validated inference model available. Use authorized demo files only."
    )
    f = st.file_uploader("WAV up to 60 seconds", type="wav")
    if f:
        try:
            if f.size > 12 * 1024**2:
                raise ValueError("Use a WAV under 12 MiB")
            x, sr = decode(io.BytesIO(f.getvalue()))
            w = windows(x, sr)

            st.write(f"{sr} Hz · {len(w)} windows · Basic signal checks passed")
            st.line_chart(x[:: max(1, len(x) // 2000)])
            st.caption(
                "First five seconds · log mel energy · low frequencies at bottom"
            )
            m = logmel(w[0])
            st.image(np.flipud((m - m.min()) / max(float(np.ptp(m)), 1e-6)), clamp=True)
        except (ValueError, RuntimeError) as exc:
            st.error(f"Re-record · {exc}")
