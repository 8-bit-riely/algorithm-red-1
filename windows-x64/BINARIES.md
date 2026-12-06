# Windows x64 binaries

The original Windows distribution ZIP contains two prebuilt executables:

- `bin/algo1287-cpu-check.exe` (~240 KB) — CPU check for the 1287 circuit simulator
- `bin/algo1636-phase.exe` (~480 KB) — phase scoring against the retained 1636 model

These are unsigned x64 binaries built for Windows. They are not uploaded to this repository to keep the tree lightweight and avoid binary hosting questions. Download the original `Algorithm-Red-1-Windows-x64.zip` if you need the ready-to-run executables.

Sources needed to rebuild them are under `source/` in the same ZIP (and partially mirrored in the main algorithm folders of this repo). Use `build-windows.cmd` from a Visual Studio x64 Native Tools prompt.

SHA256SUMS in the original ZIP covers the shipped files.
