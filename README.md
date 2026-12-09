# How Much Validation Does Prompt Optimization really Need?

**Parent-Carry Sampling, Racing and a Hybrid approach**
Velissarios Christodoulou and Luan Minh Dang · Stanford University

Code and reproduction artifacts for the CS 224V final report with the title above.
Public repository: [https://github.com/luanmdang/how-much-validation-does-prompt-optimization-really-need](https://github.com/luanmdang/how-much-validation-does-prompt-optimization-really-need). Parent-carry sampling
retests questions with variable historical outcomes; racing stops losing challengers early;
the hybrid adds measurements to improve the per-item scores used for GEPA parent selection.

In four live seeds on HotpotQA, parent-carry sampling validated 22.25 candidates per run,
compared with 11.25 for full validation. Its mean test advantage was 1.58 percentage points
(95% interval −0.8 to +4.0). The hybrid better preserved the recorded winner in replay.
The live accuracy ranking remains uncertain.

## Install

Python 3.11 or newer. Clone the standalone repository:

```bash
git clone https://github.com/luanmdang/how-much-validation-does-prompt-optimization-really-need.git
cd how-much-validation-does-prompt-optimization-really-need
python -m venv .venv
source .venv/bin/activate
pip install -e '.[test]'
python scripts/verify_data.py
pytest -q
```

For parent-selection replay and live experiments, install the exact GEPA revision used in the paper:

```bash
pip install 'gepa @ git+https://github.com/gepa-ai/gepa.git@ce5b0d6e3d6af6c6dbec6de2c54536bbb961d309'
```

For live search, also install `pip install -e '.[live]'`. Use `uv sync --locked --extra test --extra live` to install the locked environment.
The dependency lock records a
resolved environment; DSPy 3.3.1 and the GEPA revision above are the historical pins.
Other resolved versions are for this release and are not claimed to be the original environment.

## Quick start (no model calls)

```bash
python experiments/racing_replay/round3.py --trials 20 --out /tmp/racing-smoke.json
python experiments/sampler_comparison/report.py
python experiments/live_search/run.py --arm full --seed 0 --out runs/full_s0 --dry-run
```

Twenty replay trials are a smoke check, not the paper result. Use 3,000 for the reported protocol.

## Reproduce the paper

| Experiment | Instructions | Included evidence |
|---|---|---|
| Parent-carry sampler comparison | [Sampler comparison](experiments/sampler_comparison/README.md) | HotpotQA per-draw summary; selector implementations |
| Racing and fixed subsets | [Racing replay](experiments/racing_replay/README.md) | 21 × 300 × 10 rollout matrix and reference outputs |
| Winner agreement and parent TV | [Parent selection](experiments/parent_selection/README.md) | Four full-validation trajectories and reference outputs |
| Four-arm live search | [Live search](experiments/live_search/README.md) | Frozen task fixture, configuration, per-seed summaries |
| Full-evaluation noise reference | [Noise reference](experiments/noise_reference/README.md) | Repeated matrix and pooled live observations |

The sampler comparison uses Qwen3-14B supplied-context trajectories. Racing's repeated
matrix uses a Qwen3-8B retrieval program. Live search uses Qwen3-8B with supplied passages.
Their cost denominators differ: sampler-comparison cost is projected dollars including
proposal and selector calls; racing and parent-selection cost counts validation rollouts.
Live budgets count search task executions, including proposal minibatches; reflection and
final test calls are additional. Replay holds candidate sequences fixed.

## Code

`src/validation_sampling/` contains `parent_carry.py`, `racing.py`, `hybrid.py`, GEPA
adapters, and the shared live runner. The grouped LLM selector and mini-SWE-agent
baseline retain their tested support modules; versioned names there reflect actual
inheritance dependencies. `configs/` records paper settings. `results/reference/`
contains saved evidence; new runs go under ignored `runs/` or `outputs/` directories.
See [data/README.md](data/README.md) for schemas and provenance.

## Reproduction limits

This release includes the code, frozen inputs, and reference summaries listed above. The raw Qwen3-14B
sampler comparison bundle (including price catalog, method freeze, and model responses)
and the sixteen raw live run directories are not present in this checkout. Available
summaries are included, but they do not permit independently auditing every paper column.
The experiment READMEs identify these limits. Fresh live searches are stochastic and are
not expected to reproduce identical prompts or scores.

See [`CITATION.cff`](CITATION.cff) for the report title, authors, and software citation metadata.

## License

The project code is released under the [MIT License](LICENSE). No upstream library is
vendored. GEPA, DSPy, mini-SWE-agent, HotpotQA, and Qwen retain their respective licenses
and attribution requirements.
