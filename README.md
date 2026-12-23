# ai-use-register

Review a [YAML inventory](register.yaml) for missing controls. The example uses the impact supplied by the reviewer as the risk tier. Every system needs an owner. Medium and high impact systems also require `human_review: true`.

The draft assistant has no gaps. The eligibility recommendation needs human review. A valid inventory produces a JSON report even when gaps exist. Invalid tiers and duplicate names stop the run.

These teaching rules do not establish ISO/IEC 42001 conformity.

## Try the example

Use Python 3.12 in a fresh virtual environment from the repository root.

```sh
python -m pip install -r requirements.txt
python app.py register.yaml
python -m unittest -v
```

## Related work

[rag-citation-checks](https://github.com/TheAlgoDev/rag-citation-checks) · [Thompson Axiomata LLC](https://thompsonaxiomata.com/)
