# alter_ego

| Environment                  | Language / Tools                                   | Project Configuration           |
| :--------------------------- | :------------------------------------------------- | :------------------------------ |
| 🐍 **Python:** 3.6+ syntax   | 🛠️ **C/C++:** MSVC / GCC                           | ⚖️ **License:** [GNU GPLv3](LICENSE) |
| 🛡️ **Conduct:** Covenant 2.1 | 🐛 **Tracking:** [Open Issues](https://github.com) | 🚀 **Type:** Learning Workspace |

A small collection of Python utility scripts and models. This repository contains a set of standalone scripts used for simple data checks and modeling tasks. The primary entrypoint in this workspace is `trinity_study_model.py`.

## Requirements

- Python 3.6 or newer; the scripts use f-string syntax. This is a syntax-based minimum, not a claim that every Python version has been tested.
- No third-party packages are required. The scripts use the Python standard library and, where needed, local modules included in this repository.

## Quick start

1. (Optional) Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\Scripts\Activate.ps1  # PowerShell
# macOS / Linux
source .venv/bin/activate
```

2. Run the main script:

```bash
python trinity_study_model.py
```

Replace `trinity_study_model.py` with any other script name to run that script directly.

## Files

- [admission_checker.py](admission_checker.py) : Admission-related checks and validators.
- [existence_length.py](existence_length.py) : Utility for computing/validating existence lengths.
- [iostream.py](iostream.py) : IO helpers and stream utilities.
- [map.json](map.json) : JSON data used by one or more scripts.
- [extensive_map.json](extensive_map.json) : Larger JSON dataset.
- [Ahisu_Fortune_Sewanu.json](Ahisu_Fortune_Sewanu.json) : Project-specific data file.
- [trinity_study_model.py](trinity_study_model.py) : Main study/model script (entrypoint).

## Contributing

Contributions are welcome. Open an issue or submit a pull request with a clear description of the change.

## License

This project is licensed under the GNU General Public License, version 3 only
(GPL-3.0-only). See [LICENSE](LICENSE) for the full license text. The Python
source files carry SPDX license identifiers; other project files are covered
by the same license unless a file states otherwise.

---

_Generated README — edit as needed to add project-specific details._
