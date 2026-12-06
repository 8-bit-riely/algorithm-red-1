# Algorithm-Red-1 (Windows x64 distribution)

Algorithm-Red-1 is hybrid quantum-classical research by Riely Dionne. Parameterized quantum circuits produce measurements; classical code reconstructs relationships, scores candidate actions and applies feedback.

## What actually ran

| Physical IQM backend | Jobs in this inventory | Shots | Role |
|---|---:|---:|---|
| Sirius | 30 | 18,000 | Circuit comparison and device-response decoder calibration |
| Garnet | 42 | 33,600 | Diagnostics, physical-feedback learning and paired evaluation |
| Emerald | 82 | 85,600 | Two physical campaigns; joint-measurement analysis and named-input bridge work |
| **Total** | **154** | **137,200** | The four documented campaigns, counted once |

**Garnet's measured counts were used for hybrid learning.** Eighteen Garnet jobs supplied 14,400 physical shots across three episodes. The ALGO-1287 and ALGO-1636 branch measurements fed the native core. A classical GPU optimizer used those measured inputs and verified task outcomes to produce three updates ending at the separate q256 B105 checkpoint. A joint physical sensitivity check authorized an update to branch angles in the first episode; later episodes held those branch angles while the core updated. Sirius and Emerald contributed separate hardware results; this archive does not claim those results trained B105.

**The q128 coefficients here are separate.** They came from the retained simulator-based q128 lineage. The export contains 128 circuit angles and 36 routing/strength values, without the full checkpoint, optimizer state, scoring head or private provenance. It is not a full runnable JIM model.

## What is and is not claimed

- The documented hardware runs, archived counts and bounded Garnet feedback-to-checkpoint chain are real.
- ALGO-1557 reconstructs relationships from provided observations. The included Emerald example uses eight aggregated counts from a physical run. ALGO-1557 itself is classical post-processing.
- No demonstrated quantum advantage, general learning improvement, or better selected action in the recorded matched evaluation. This was not full-QPU optimization of all model parameters.
- The staged Emerald bridge is source for review, not a production deployment. The examples below run on CPU and do not submit a new hardware job.

## Run on a Windows PC (x64)

Extract the original ZIP (or use the sources here). Open PowerShell in the folder, then run:

    .\verify-local.cmd

Install Python 3.10 or newer if not already present. Python is required for the original ALGO-1557 and the 1636 comparison script. The two native x64 executables do not need Python or Visual Studio. They are unsigned.

Run the original entry points separately:

    .\bin\algo1287-cpu-check.exe
    py -B source\1557\hybrid_example.py --counts evidence\emerald-S04-pair-target-counts.json
    .\bin\algo1636-phase.exe score model\algo1636-retained.model fixtures\1636-phase-cases.txt

If your Python command is python instead of py, substitute it above.
1287 executes the existing circuit simulator across all eight 16-angle blocks. 1557 reconstructs the joint table from the included Emerald count extract. 1636 scores the saved phase cases using the retained model and the existing revised implementation. Its output is four logits per mode: joint, product and disabled. It does not train during verification.

Rebuild with build-windows.cmd from Visual Studio's x64 Native Tools Command Prompt. SHA256SUMS covers the shipped files, before any rebuild.

Original QPU circuit examples and archived counts are in evidence/.
Local checks do not submit jobs. No app UI, no new pipeline, no full private checkpoints, and no Golay work. See LICENSE and NOTICE.md for rights.

---

*Binaries (`bin/*.exe`) and the retained model file are in the original Windows ZIP and are not duplicated here to keep the repository lightweight. Sources, evidence circuits, verification scripts, and coefficients are included below.*
