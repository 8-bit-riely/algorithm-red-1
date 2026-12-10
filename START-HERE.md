# Algorithm Red 1 evidence

Start with the measured Sirius, Emerald, and Garnet findings and their [research evidence](docs/RESEARCH-EVIDENCE.md). From the root of a fresh checkout, run:

```sh
python3 -I -S -B verify-evidence.py
```

The release was tested with CPython 3.14.10 and the standard library only. The command reads both checked-in ZIPs without a provider login. It decodes the original return bodies, compares every shot word with the earlier public export, checks their histograms and 108 original circuit sources, and replays the reported Sirius and Emerald contrasts. For Garnet it recomputes the measured input features and checks the retained update/hold decisions and B105 lineage links.

Inspect [the audit supplement](Algorithm-Red-1-Audit-Evidence.zip) for those original result bodies and OpenQASM files, the manifest, and the published proof and receipt projections. Inspect [the previously released measured bundle](Algorithm-Red-1-Measured-Evidence-6455.zip) for the packed words, histograms, checkpoint links, and bundled ALGO-1557 sources and tests.

## Retained owner archive

The historical private archive preserves the full q128 replay and source, the 154-job evidence tree, the ALGO-1557 measured research and named-input bridge, the 21 original learning records, the q256 B105 checkpoint, and research revisions. An authorized holder of that archive can additionally run:

```sh
python3 -I -S -B verify-evidence.py --owner-archive /path/to/retained/archive
```

The owner mode checks the saved job identities, count totals, hash-pinned source and raw bytes, and exact final checkpoint file. [Evidence scope and the seven review answers](docs/RESEARCH-EVIDENCE.md#independent-audit-questions) state which verification legs are available publicly.
