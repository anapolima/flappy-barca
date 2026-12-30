from pathlib import Path
import sys


def asset_path(*parts):
    """Return an asset path that works from source and PyInstaller builds."""
    base_path = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return str(base_path.joinpath("assets", *parts))
