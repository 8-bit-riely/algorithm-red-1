# Remaining contents

The full research archive contains approximately 1,069 files (circuits, job records, proofs, learning audits, measured-data research, and supporting sources).

Core pieces already placed in this repository:
- Top-level README, START-HERE, and verify-evidence.py
- ALGO-1557 current source (core, hybrid example, package init)
- Example circuit from Sirius30

The remaining hardware job records, full circuit sets, learning-audit JSONs, q128 profile files, and research revisions are best added with a normal `git push` from a local clone. Large data files (covariance records, full shot CSVs, etc.) are under GitHub's file-size limits but are more practical to push in bulk.

To complete the tree locally:

```sh
git clone https://github.com/8-bit-riely/algorithm-red-1.git
# copy the remaining scrubbed folders into the clone
git add .
git commit -m "Add remaining hardware records and algorithm sources"
git push
```

The verification script expects the full layout described in START-HERE.md once the remaining files are present.
