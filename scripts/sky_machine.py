#!/usr/bin/env python3
"""Entry point: ``python3 scripts/sky_machine.py --json '<birth data>'``.

The engine is the ``sky_machine`` package next to this file (standard library only).
It prints the computed chart as JSON.
"""

import sys

# Keep the installed skill folder clean: do not write __pycache__ files next to it.
sys.dont_write_bytecode = True

from pathlib import Path  # noqa: E402

# The package folder sits beside this file. Python prefers a package folder over a
# module of the same name, so the import below loads the package, not this file.
_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from sky_machine.cli import main  # noqa: E402

raise SystemExit(main())
