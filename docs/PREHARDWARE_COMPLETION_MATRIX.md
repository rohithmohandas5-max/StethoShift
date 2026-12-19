# Pre-hardware acceptance matrix

Scope at 8B and exit checks for 8C. [Current gate decisions](PREHARDWARE_READINESS.md) supersede historical roadmap priorities. Synthetic verification never establishes physical validity.

Stage | Existing implementation and regression | Gap and acceptance test | External gate | Entry status
---|---|---|---|---
1 | Single writer, 15 complete registries, previous ZIP digest and private parent match | Recover closed marker and preserve evidence | None | VERIFIED
2 | passes.py and test_integrity5, one handset | Separate device from role, 16 events and 48 slots, no handset reuse | Third model | PARTIAL
3 | acquisition.segment and test_calibration8 | Verify all required captures and remounts, drift and mixed rates, prevent incomplete formal approval | Physical repeats | PARTIAL
4 | pilot and test_pilot | Three-way generated WAV, free-air swap, exclude engineering | Manual recording | NOT_STARTED
5 | app.py and test_reporting | Offline regenerated charts, safe failures and AppTest | None | PARTIAL
6 | controls7, test_order7, equalisation8 | Recover exact paired switches from fresh 806, define estimands and precision | Faculty review | PARTIAL
7 | research register and GitHub audit | Check literature and handset formats, export bibliography | Firmware and rights | PARTIAL
8 | neural.py and test_neural | Explicit accelerator selection, portable checks and CPU benchmark | GPU parity | NOT_STARTED
9 | faculty brief, rig SVG and lab_pack | Printable three-phone procedure and editable academic set | Dates and templates | PARTIAL
10 | 87 local tests, separate backup branch | New regression, clean reproduction, allowlisted checksum archive | Private remote verification | PARTIAL
E1–6/9 real | DRAFT only | Independent QC and source rights | Faculty and dataset terms | BLOCKED_PERMISSION
E7/8 | Extensions | Separate endpoint, overlap and approval | Consent and feasibility | DEFERRED_WITH_REASON
E10 | Disabled | Freeze and explicit final authorization | All study gates | BLOCKED_PERMISSION

## Exit audit

Source evidence is relative to src/stethoshift unless noted. Each result covers software and documents only. The [gate table](PREHARDWARE_READINESS.md) supplies owners and current blockers.

Section | Delivery and verification | Status | Remaining acceptance boundary
---|---|---|---
1-8 | Clean prior checkpoint, original counts and private parent verified. Timeline and role conflicts resolved in preregistration. | VERIFIED | Current dates pending
9-10 | crossover.py, configs/phones.json, three.cmd. test_crossover checks both profiles and crossed positions. | VERIFIED | Anonymous roles can change by private registry. One unit cannot establish a manufacturer effect.
11-13 | phones.py independently aligns WAVs. Mixed rates, stereo, archive corruption, setting mismatch, qualification, missing links and all comparator observations tested. | VERIFIED | File screens only. Operator, settings and true physical placement still need inspection.
14 | Free swap schedule, six generated captures, recheck after deletion or substitution. | VERIFIED | Physical room evidence BLOCKED_HARDWARE
15-16 | app.py, views.py, showcase.py, demo.cmd, test_showcase and test_reporting. Verified generated traces, calibration, stale bundle refusal and acquisition plan switching. | VERIFIED | No actual exhibition display or browser pixel inspection. Clinical provider intentionally absent.
17 | compute.py, neural.py, models.py, test_neural, test_selector and CPU benchmark. | PARTIAL | Standalone GPU path requires parity. No cross-machine performance claim.
18-19 | stats.operating_points, transitions, tools/paired8.py. Test ties, unmatched roles, exact regeneration and counterexample. | VERIFIED | Lesion feasibility and physical block uncertainty pending.
20-22 | Governing DRAFT and ANALYSIS8C map E1-10, multiplicity, budgets and sensitivity assumptions. | VERIFIED | Faculty review, pilot and frozen eligibility required.
23-24 | LITERATURE, references.bib, prior-art, release and encoder audits. 29 bibliographic records including two versions of BMD-HS. | PARTIAL | Targeted, includes metadata-only entries. Full text per-study outcome extraction and weight rights incomplete.
25-26 | THREE_PHONES, positions.svg, blank intake and printable cards. Reviewed official APIs and indicative price history. | BLOCKED_EXTERNAL_INFORMATION | Verify app and OS behavior, exact third model, landed quotes, staff inspection and actual hardware.
27-30 | academic directory, editable drafts, rendered pages, 16 slide sections and notes, 52 questions and team risks. | VERIFIED | Drafts for review only. Genuine results and institutional requirements pending.
31-32 | Windows install, isolated export with spaces and Unicode, CLI demo, test and corruption checks. Aggregate-only export. | VERIFIED | Independent hardware and Linux rerun outside this session.
33-38 | Release gate index, checked publication path list, isolated release branch and checksum verification procedure. | VERIFIED | Exact remote and archive verification recorded after snapshot to avoid self-reference.
39 | Completion report and local evidence | PARTIAL | Update gates when faculty and laboratory decisions arrive.
