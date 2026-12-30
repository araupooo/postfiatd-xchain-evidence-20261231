# Postfiatd XChain claim/commit evidence

Technical evidence pack for postfiatd cross-chain bridge claim and commit mechanics at upstream pin `0085a1ff885d6a446369cf73a4430f75af22be55`.

Contents: `REPORT.md` pinned citations, `INDEX.md` claim mapping, `harness.py` stdlib synthetic model (does not execute postfiatd), `verify_upstream.sh` pin check via bash, `ci-evidence.md`, generated `logs/` and `MANIFEST.sha256`.

Run:

```bash
python3 harness.py
bash verify_upstream.sh
sha256sum -c MANIFEST.sha256
```
