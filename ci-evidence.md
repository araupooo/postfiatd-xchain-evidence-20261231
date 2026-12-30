# CI evidence

Hosted GitHub Actions workflows:

- `.github/workflows/evidence.yml` (`generate-evidence`, manual dispatch): runs harness to `logs/harness.log`, clean-copy byte comparison, `bash verify_upstream.sh` to `logs/upstream-pin.log`, generates `MANIFEST.sha256`, tamper check to `logs/tamper.log`, commits logs plus manifest.
- `.github/workflows/verify.yml` (`verify-evidence`, push and dispatch): if manifest exists, harness rerun byte-compare, `sha256sum -c MANIFEST.sha256`, pin verify, tamper abort check; skips before manifest exists.
- `.github/workflows/tamper.yml` (`tamper-abort-expected-failure`, dispatch only): appends to `harness.py` then `sha256sum -c MANIFEST.sha256`. EXPECTED TO FAIL (red); failure evidences tamper detection.

Status at authoring: workflows defined; hosted outcomes are in the Actions tab. No hosted run claimed beyond what Actions shows.
