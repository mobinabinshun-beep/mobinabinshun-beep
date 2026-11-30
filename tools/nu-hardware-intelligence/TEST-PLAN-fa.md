# N.U Hardware Intelligence — Test Plan

**ID:** NUD-HWI-QA-001  
**Status:** TEST PLAN; no physical Windows test is claimed.

| Test | Environment | Expected result |
|---|---|---|
| HWI-T01 | Windows 7 SP1 x86 / PowerShell 2 | Report and CSV files generated |
| HWI-T02 | Windows 7 SP1 x64 / PowerShell 2 | x64 architecture detected |
| HWI-T03 | Internet disconnected | Full run; no network access |
| HWI-T04 | WMI query failure | Graceful unavailable result |
| HWI-T05 | PnP device error | Device name, PNP ID and error code recorded |
| HWI-T06 | Non-admin user | Basic report succeeds where WMI permits |
| HWI-T07 | Persian/spaced path | Report folder and files created |
| HWI-T08 | Repeated run | Timestamped reports do not overwrite |

Acceptance: no system settings changed; architecture is not guessed; reports disclose limitations; private identifiers are reviewed before sharing.

Reference target: ECS G41T-M 1.0, Intel G41 Express (VEN_8086&DEV_2E32), Windows 7 x86. Re-read CPU/RAM from actual execution rather than relying on historical chat details.
