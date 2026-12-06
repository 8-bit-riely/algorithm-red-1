# Algorithm-Red-1 | Complete research handoff

Private owner archive prepared for open release. This is the circuit-model and quantum-algorithm work.

| Folder | What is here |
|---|---|
| 01-q128 | Verified Fedora x86-64 runner, retained 128-angle model, exact profile/version, update provenance and original frozen replay. This path runs on CPU without a QPU or internet. |
| 02-algorithms | ALGO-1287 native circuit, phase continuation and q128 source; ALGO-1557 corrected release, archived measured-data research and the Emerald-derived named-input bridge; ALGO-1636 native implementation and bindings, with the revised q128 model source. These sources are not a standalone build of the entire JIM OS. |
| 03-hardware | Sirius30, Garnet42, Emerald32 and Emerald50. Circuit sources, job lists, provider results and measured counts. The 124 Garnet/Emerald proofs are individually bound to their original raw-result hashes; Sirius30 has its original provider results and recorded hashes. Additional Sirius diagnostic follow-up is labeled separately, not added to the main totals. |
| 04-q256-B105 | Original retained 256-angle checkpoint and all three Garnet learning episodes: measured inputs, decisions, outcomes, validation, updates, and committed children. No staged q256 executable or claim that this data file is a standalone application. |
| 05-research-revisions | Separate post-checkpoint phase learner, capacity comparisons, input-frame and operator experiments, and hosted emulation. These do not silently replace the retained models. |
| AUDIT-INDEX.json | Per-job evidence paths and hashes plus the 21 hash-pinned Garnet learning records. |
| verify-evidence.py | Offline audit of the four campaign totals, raw proofs, circuit files, model identities, and the retained learning chain. |

## Start here depending on what you need

- **Run q128:** on Fedora x86-64, extract and run `chmod +x 01-q128/q128/jim-red1-q128-angled`, then `python3 -IB 01-q128/q128/verify.py`.
- **Trace hardware into a saved model:** open `03-hardware/Garnet42/learning-audit/M04_THREE_LEARNING_EPISODES.json`. The 18 physical learning jobs supplied 14,400 measured shots to the two branches. Verified task feedback was used by the native GPU optimizer and committed three children. The final hash is the exact B105 file in folder 04. This was hybrid learning, not full-QPU optimization of every parameter. The paired evaluation did not demonstrate a better selected action.
- **Inspect ALGO-1557 on physical data:** see `02-algorithms/1557/measured-research/docs/METHODS.md` and its retained records. `Emerald-native-bridge` preserves the staged named-input code and its qualification reports. Data qualification is not production deployment.
- **Check the archive:** `sha256sum -c SHA256SUMS` then `python3 -IB verify-evidence.py`. The 154 jobs across the four main campaign folders total 137,200 shots; the imported Emerald32 references are not counted twice.

Large private checkpoints and Fedora-specific binaries may be omitted or replaced with build notes in the public tree.
