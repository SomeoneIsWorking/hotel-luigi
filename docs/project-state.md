# Project state

Current focus: none.

| ID | Capability | State | Evidence / dependency | Goals |
|----|------------|-------|-----------------------|-------|
| S001 | hotel-luigi located, vetted and pinned | verified | `upstream/` at v0.2.27 `707f9dd`; vetting in `docs/setup.md` | G001 |
| S002 | Runs on Fedora from the user's dump | verified | `tools.hotel perf --host local --name fedora`: title, cutscene, hotel (copied from the Ally's build) | G001 |
| S003 | Runs on the Ally from the user's dump | verified | `tools.hotel perf --name ally-30fps`: title, cutscene, lobby | G001 |
| S004 | Desktop and menu shortcuts on Fedora | verified | `tools.hotel install --host local` | G001 |
| S005 | Desktop, menu and Steam shortcuts on the Ally | verified | `tools.hotel install`; Steam lists "Luigi's Mansion 3 (Hotel Luigi)" | G001 |
| S006 | Ally frame rate, pacing and CPU/GPU load measured | partial | lobby at 30 and 60 fps, one run each (`docs/performance.md`); no walking/ghost stretch, no run-to-run spread | G002 |
| S007 | 60 fps on the Ally | missing | 49 fps median in the lobby, GPU-bound ([0002](issues/0002-ally-60fps-gpu-bound.md)) | G002 |

## Comparison baseline

Luigi's Mansion 3 on the Nintendo Switch (and in a Switch emulator): 30 fps, 720p docked.
