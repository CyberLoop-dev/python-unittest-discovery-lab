<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:34d399&height=180&section=header&text=Unittest%20Discovery%20Lab&fontSize=34&fontColor=ffffff" width="100%" alt="Unittest Discovery Lab banner"></p>
<p align="center"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=1000&color=34d399&center=true&vCenter=true&width=680&lines=See%20exactly%20which%20Python%20tests%20unittest%20finds" alt="Animated project tagline"></p>
<p align="center"><img src="assets/mark.svg" width="100" alt="Unittest Discovery Lab custom mark"></p>
<p align="center"><img src="https://img.shields.io/github/license/CyberLoop-dev/python-unittest-discovery-lab?style=flat-square" alt="License"><img src="https://img.shields.io/github/languages/top/CyberLoop-dev/python-unittest-discovery-lab?style=flat-square" alt="Language"><img src="https://img.shields.io/github/stars/CyberLoop-dev/python-unittest-discovery-lab?style=flat-square" alt="Stars"><img src="https://img.shields.io/github/last-commit/CyberLoop-dev/python-unittest-discovery-lab?style=flat-square" alt="Last commit"></p>

## 🧭 Overview
A lightweight Python CLI that previews the test cases found by `unittest.TestLoader.discover`. Change the start directory, filename pattern, and top-level package directory, then optionally run the discovered suite.

## ✨ Features
- 🔎 List discovered test IDs without running the suite by default.
- 🗂️ Change the start directory and `test*.py` filename pattern.
- 📦 Set the top-level import directory for package discovery.
- ▶️ Add `--run` to execute the exact suite that was listed.
- 🧪 Includes example tests plus a non-matching helper module.

## 🎬 Demo
No hosted demo is published. Run the project locally using the steps below; all processing stays on your device.

## 🚀 Quick Start
Requires Python 3.10 or newer.
```bash
python -m unittest_discovery_lab
python -m unittest_discovery_lab --start-directory examples/tests --top-level-directory examples --run
python -m unittest discover -s tests -v
```
Optional editable install: `python -m pip install -e .`.

## 🧰 Tech Stack
- Python 3.10+ standard library (`unittest`, `argparse`)
- Setuptools project metadata
- No runtime dependencies

## 🗂️ Folder Structure
```text
python-unittest-discovery-lab/
├── assets/mark.svg
├── examples/
│   └── tests/{__init__.py,test_math.py,test_text.py,helper.py}
├── tests/{__init__.py,test_cli.py}
├── unittest_discovery_lab/
│   ├── __init__.py
│   ├── __main__.py
│   └── cli.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## 🗺️ Roadmap
- [ ] Show why a test module was skipped by the selected pattern.
- [ ] Add a comparison of package and non-package discovery layouts.
- [ ] Explain importable test names and top-level directories.

## 🤝 Contributing
Issues and pull requests are welcome. Keep changes small, document behavior, and add tests for new logic where practical.

## 📄 License
Released under the [MIT License](LICENSE).

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:34d399,100:111827&height=100&section=footer" width="100%" alt="Footer wave"></p>
