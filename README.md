# py-script-cage

A lightweight runtime filesystem sandbox for Python scripts. **py-scriptbox** intercepts standard file and directory operations via runtime monkey-patching, automatically redirecting all paths into an isolated target folder to prevent unauthorized access to the host filesystem.

---

## Features
- **Zero External Dependencies:** Built purely with Python's standard library (`builtins`, `os`, `pathlib`).
- **Transparent Path Redirection:** Automatically rewrites paths passed to `open()`, `os.listdir()`, `os.rename()`, `os.mkdir()`, and `os.remove()` into a locked `safe_folder/`.
- **Path Traversal Protection:** Strips parent-directory escapes (`../`) and absolute drive paths (`C:\...`) using `pathlib`.
- **Isolated Script Runner:** Executes external `.py` scripts inside the sandboxed working directory.

---

## Project Structure
```text
py-scriptbox/
├── guard.py          # Core monkey-patching sandbox & script runner
├── script/
│   └── test.py       # Sample script to run inside the sandbox
├── safe_folder/      # Isolated runtime directory (auto-created)
├── .gitignore
└── README.md
```

---

## Quick Start

### 1. Clone the repository
```bash
git clone https://github.com
cd py-scriptbox
```

### 2. Place your target script in `script/test.py`
```python
import os

# Attempts to write outside the sandbox are automatically redirected
with open(r"C:\Windows\example.txt", "w") as f:
    f.write("Contained safely inside safe_folder!")

print("Files inside sandbox:", os.listdir())
```

### 3. Run the sandbox
```bash
python guard.py
```

---

## How It Works
Before executing a target script, `guard.py` stores references to Python's native I/O functions and replaces them with path-sanitizing wrappers:
1. Any incoming `str` or `Path` argument is normalized via `Path(path).name`.
2. The sanitized filename is joined with the resolved `SAFE_FOLDER` path.
3. The underlying native function executes strictly within `SAFE_FOLDER`.

---

## Security Disclaimer
`py-scriptbox` is designed for **educational purposes, local script containment, and preventing accidental filesystem modifications**. Because it operates at the Python runtime layer via monkey-patching, it should not be used as the sole security boundary for executing untrusted or malicious code from external users (for strict OS-level isolation, pair it with containers or WebAssembly runtimes like Pyodide).

---

## License
MIT License
