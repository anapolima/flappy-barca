from pathlib import Path
import sys


def asset_path(*parts):
    """Return an asset path that works from source and PyInstaller builds."""
    bundled_base = getattr(sys, "_MEIPASS", None)
    if bundled_base:
        bundled_asset = Path(bundled_base).joinpath("assets", *parts)
        if bundled_asset.exists():
            return str(bundled_asset)

        # In the tutorial build, assets are distributed beside the one-file exe.
        executable_base = Path(sys.executable).resolve().parent
        return str(executable_base.joinpath("assets", *parts))

    source_base = Path(__file__).resolve().parent
    return str(source_base.joinpath("assets", *parts))
