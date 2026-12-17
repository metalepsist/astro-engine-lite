#!/usr/bin/env python3
"""Entry point: ``python3 scripts/astro_engine.py --json '<birth data>'``.

The engine is the ``astro_engine`` package next to this file (standard library only).
It prints the computed chart as JSON.
"""

import sys
from pathlib import Path

# The package folder sits beside this file. Python prefers a package folder over a
# module of the same name, so the import below loads the package, not this file.
_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from astro_engine.cli import main  # noqa: E402

raise SystemExit(main())
