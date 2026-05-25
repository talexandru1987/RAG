from __future__ import annotations

import os
from pathlib import Path


def _install_container_launchers() -> None:
    if os.name != "posix":
        return
    app_dir = Path("/app")
    if not app_dir.exists():
        return
    launchers = {
        Path("/ingest.py"): app_dir / "ingest.py",
        Path("/app.py"): app_dir / "app.py",
    }
    for launcher_path, target_path in launchers.items():
        if launcher_path.exists() or not target_path.exists():
            continue
        try:
            launcher_path.write_text(
                "from __future__ import annotations\n"
                "import runpy\n"
                "import sys\n"
                "from pathlib import Path\n"
                "APP_DIR = Path('/app')\n"
                "sys.path.insert(0, str(APP_DIR))\n"
                f"runpy.run_path(str(APP_DIR / '{target_path.name}'), run_name='__main__')\n",
                encoding="utf-8",
            )
        except OSError:
            pass


_install_container_launchers()
