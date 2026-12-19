# Calibration integrity | provisional

## Schema 3 | provisional hold

Across every qualified comparator observation, any measured center with relative response range above 3 dB holds the whole candidate, including edge and otherwise unusable bins. Exactly 3 dB passes this screen. Both PHONE_A and LAB_REFERENCE use this rule. Previously schema 3 trimmed comparator bins like targets. No documented exception justified the discrepancy. Keep per-bin exclusion for targets. Require matching finite 17-center grids, complete sequential playback and all four confirmed physical calibration blocks. Simulated blocks can produce only a software diagnostic. Engineering and evaluation never select a band. File completeness, technical eligibility and manual approval are separate. See [operator checks](THREE_PHONES.md).

Legacy plans recover playback length in memory from the hash-checked playlist. Prior summary and review snapshots remain private. Historical independent_mounts recorded scheduled labels. Current counts require explicit operator confirmation. No backfill.

## Earlier paired profile

At the reviewed revision the same three placements and nine passes produced a mock 89.09 to 179.59 Hz band in one order and none in reverse. A placement dictionary had discarded later reference readings. The regression fixture deliberately injects an 8 dB reference discrepancy. The new reporter preserves every qualified take, links targets to a specific reference and returns no band in either order.

Within each batch the analysis separates session, phantom, playback gain, configuration, fixture and acquisition type. Recording gain must be constant per device within a profile. Changed settings require a new session. A session/pass pair has exactly one reference and one take per declared target. Missing or conflicting qualified members withhold that profile. Rejected attempts remain visible. Repeated attempts cannot replace a qualified take. Resolve a missing member by importing the genuine matching file for the same pass, never a later replay. If lost, document it and acquire a complete independent calibration series under a new session.

Use a new placement identifier only after a physical remount. Use reference_placement for the separate reference remount. Older declarations without it inherit placement and need manual confirmation of reference independence. Each required channel must cover at least three distinct placements. Repeats have no additional placement weight. Every observation can veto a bin. There is no averaging away an outlier. Reference range above 3 dB at any measured center withholds the whole candidate and lists unstable centers. Missing or incompatible frequency grids and gain conflicts also withhold the band. Evaluate the remaining bins using [the pilot rules](RIG_PILOT_PROTOCOL.md). Evaluate measurements from the evaluation role separately. Never use them to select the calibration band.

Keep passes.json and session.md private. Audit calibration links, placements, observations, issues and candidate_hz. engineering.json omits pass metadata. SHA-256 verifies archived bytes against the recorded digest. These checks cannot prove an operator's declaration or detect every transformed copy. No threshold has been validated on physical captures.
