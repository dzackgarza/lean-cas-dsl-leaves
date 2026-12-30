"""Select the requested engine interpreter before importing an aggregate."""

from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path
from types import ModuleType

_CONTAINER_PYTHON = Path("/sage/.venv/bin/python3")
_REEXEC = "CAS_LEAVES_ENGINE_REEXEC"


def _restart(path: str, choice: str) -> None:
    os.execve(path, [path, *sys.argv], os.environ | {_REEXEC: choice})


def require_engine(variable: str = "", modules: tuple[str, ...] = ("sage.all",)) -> ModuleType:
    """Honor one explicit executable, including a path with spaces."""
    selected = os.environ.get(variable)
    if selected is not None:
        choice = f"{variable}={selected}"
        if os.environ.get(_REEXEC) != choice:
            try:
                if Path(selected).is_file() and os.access(selected, os.X_OK):
                    _restart(selected, choice)
            except OSError as exc:
                sys.stderr.write(f"{choice}: {exc}\n")
                sys.exit(78)
            sys.stderr.write(f"{choice} is not an executable file\n")
            sys.exit(78)
    for module in modules:
        try:
            return importlib.import_module(module)
        except ModuleNotFoundError as exc:
            if exc.name not in {module, module.split(".")[0]}:
                raise
    if selected is None and not os.environ.get(_REEXEC):
        if _CONTAINER_PYTHON.is_file() and os.access(_CONTAINER_PYTHON, os.X_OK):
            _restart(str(_CONTAINER_PYTHON), "container")
    joined = " or ".join(modules)
    sys.stderr.write(f"{sys.argv[0]}: {joined} is not importable under {sys.executable}\n")
    sys.exit(69)
