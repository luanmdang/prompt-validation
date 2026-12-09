# Data

`manifest.json` records the source code revision, SHA-256 hashes, sizes, and missing artifacts.
Run `python scripts/verify_data.py` from the repository root to verify bundled inputs.

| File | Contents |
|---|---|
| `hotpot_qwen3_8b_oracle_r10.jsonl` | 21 candidates × 300 validation items, 10 binary rollouts each; fields `split`, `cand`, `item`, `p`, `scores` |
| `parent_trajectories.json` | Four live full-validation trajectories, recorded candidate scores and actual parent links |
| `live_mid_matrix.json.gz` | 53 fully measured live prompts, mostly one or two observations per item; input to the fitted noise model |
| `hotpot_fixture.json.gz` | Frozen supplied-context HotpotQA splits: 150 proposal, 300 validation, 300 test; IDs, questions, passages, answers |

The repeated-rollout matrix was produced by rescoring a GEPA artifact retrieval run.
It is not the same task program as the supplied-context live fixture. Item indices in
that matrix are local to the recorded validation split. Raw collection logs are absent.
The live fixture is copied unchanged from the study's frozen fixture; its digest is the
split identity, and the loader rejects duplicate instance IDs across splits.

HotpotQA is the underlying dataset (Yang et al., 2018). Dataset content retains its
upstream terms; the project's MIT code license does not relicense that content.
Reference measurements live in `results/reference/`. Raw missing bundles are enumerated
in the manifest, with original source hashes retained in the sampler-comparison evidence.
