# Process-Based WoW Farmbot

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![x86/x64 Assembly](https://img.shields.io/badge/x86%2Fx64_Assembly-654FF0?style=flat-square)
![Tkinter](https://img.shields.io/badge/Tkinter-3776AB?style=flat-square&logo=python&logoColor=white)
![Win32 API](https://img.shields.io/badge/Win32_API-0078D6?style=flat-square)
![ctypes](https://img.shields.io/badge/ctypes-3776AB?style=flat-square&logo=python&logoColor=white)
![MSVC](https://img.shields.io/badge/MSVC-5C2D91?style=flat-square)
![Zig](https://img.shields.io/badge/Zig-F7A41D?style=flat-square&logo=zig&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat-square&logo=windows&logoColor=white)

*Technology stack of the full project, including private components. Only selected high-level Python code is published here.*

> [!IMPORTANT]
> **This is a public partial version of the project.** The low-level source files — including **all C and assembler code, native loaders, shellcode, injection, anti-cheat evasion, process-memory access and native communication** — are intentionally **not included**. Python wrappers and live bot controllers tied to those components are also omitted. The repository does **not** run as-is as a farming bot and is published only to present the project. The full source is kept private. If you are interested in the full version, contact me on Telegram: [@ambiexc](https://t.me/ambiexc).

### About

A personal reverse-engineering and Windows-internals project: a farming bot for
a private World of Warcraft server, built around a **process / memory-based**
approach rather than screen- or pixel-reading. The server name is withheld.

The original implementation worked directly with the game client's process memory.
This allowed several clients to run in parallel, with windows minimized or in the
background, and provided more precise state information than pixel-based automation.
The public excerpts do not access a game process.

### Where the real work was

The farming logic — the "what to do" layer — took under an hour: a fairly plain
state machine. Most of a week went into researching interaction with the server's
anti-cheat. That was the hardest part of the project.

At a high level, the private research touched shellcode, thread hijacking, manual
mapping and a custom loader. **Implementation details and code for these techniques
are intentionally omitted.**

The project provided hands-on experience with Windows process memory, threads,
module loading, reverse engineering and debugging in an adversarial environment.

> [!NOTE]
> The original process-based implementation should be treated as **DETECTABLE**. This public release makes no claim of anti-cheat invisibility.
> The project is shared for **education, research and portfolio presentation**. Automation of this kind can violate game rules and lead to account bans; it should not be used against a live service.
> **Low-level implementation and anti-cheat bypass code are not published.**

Tools in the original project: Python, Tkinter, C, C++, x86/x64 assembler, Win32 API,
ctypes, MSVC and Zig.
**Only the selected Python layer is published here.**


The retained Python components are separated from the private backend:

- `policy.py` defines its recovery threshold locally instead of importing the private spell reader.
- `paths.py` contains only project and settings paths, with no native binary location.
- The rotation editor accepts a spell catalog supplied by the caller; it does not inspect the game.
- The decision and progress-monitoring functions work with supplied data, without reading or controlling a process.

This repository is a collection of portfolio excerpts, not a runnable bot. No game
connection, launchers or native build pipeline are provided.

---

### Public partial version

**Included:**

| Part | Files |
|---|---|
| Settings validation and JSON persistence | `ambivalence_control/config/settings.py` |
| Example settings without personal values | `farm_settings.example.json` |
| Standalone Tkinter rotation editor | `ambivalence_control/ui/rotation.py` |
| Tkinter palette and widget styling | `ambivalence_control/ui/theme.py` |
| High-level attacker selection and resource-recovery decisions | `ambivalence_control/farming/policy.py` |
| Progress monitoring over caller-supplied snapshots | `ambivalence_control/farming/activity.py` |
| Control-flow exception types | `ambivalence_control/farming/errors.py` |
| Package metadata and local settings paths | `pyproject.toml`, `ambivalence_control/paths.py`, package `__init__.py` files |

**Not included:**

| Part | Excluded files or directories |
|---|---|
| All C, C++, headers, assembler, native resources and native build scripts | Entire `ambivalence_control/loader/` directory, including `native/` |
| Anti-cheat evasion, shellcode, thread and handle hijacking, manual mapping and stack spoofing | All related implementations inside the excluded loader tree |
| Process-memory readers, client offsets, profiles, spell readers, native bridges and transports | Entire `ambivalence_control/client/` directory |
| Windows process access, input diagnostics and hotkeys | Entire `ambivalence_control/platform/` directory |
| Live farming, combat, movement and maintenance orchestration | `ambivalence_control/farming/controller.py`, `ambivalence_control/farming/maintenance.py` |
| Live control panel and overlay connected to the private backend | `ambivalence_control/ui/panel.py`, `ambivalence_control/ui/overlay.py` |
| Application entry points and elevated launchers | `ambivalence_control/__main__.py`, `RUN_GUI.pyw`, all `START*.cmd` and `START*.vbs` files |
| Process and memory diagnostic scripts | `check_pe.py`, `check_spellbook_offset.py`, `debug_spells.py` |
| Test suites and fixtures | Entire `tests/` directory and all native test files |
| Imported conversations and internal research plans | `.cloud-attachments/`, `.junie/` |
| Private configuration, logs, build outputs and binaries | Not published |
| Original Git history | Not imported; the public repository has its own history |
