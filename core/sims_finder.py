# --- core/sims_finder.py ---
import re
import sys
from pathlib import Path


def encontrar_sims() -> Path | None:
    if sys.platform == "win32":
        return _encontrar_sims_windows()
    return _encontrar_sims_linux()


def _encontrar_sims_windows() -> Path | None:
    candidatos = [
        Path("C:/Program Files (x86)/Steam/steamapps/common/The Sims 4"),
        Path("C:/Program Files/EA Games/The Sims 4"),
        Path("C:/Program Files/The Sims 4"),
    ]

    for p in candidatos:
        if p.exists() and (p / "Game").exists():
            return p

    steam_roots = [
        Path("C:/Program Files (x86)/Steam"),
        Path("C:/Program Files/Steam"),
    ]

    for root in steam_roots:
        vdf = root / "steamapps/libraryfolders.vdf"
        if not vdf.exists():
            continue
        try:
            txt = vdf.read_text(encoding="utf-8", errors="ignore")
            for p in re.findall(r'"path"\s+"([^"]+)"', txt):
                sims = Path(p.replace("\\\\", "/")) / "steamapps/common/The Sims 4"
                if sims.exists() and (sims / "Game").exists():
                    return sims
        except OSError:
            pass

    return None


def _encontrar_sims_linux() -> Path | None:
    home = Path.home()

    steam_roots = [
        home / ".local/share/Steam",
        home / ".steam/steam",
        home / "snap/steam/common/.local/share/Steam",
        home / ".var/app/com.valvesoftware.Steam/.local/share/Steam",
        home / ".var/app/com.valvesoftware.Steam/.steam/steam",
        home / ".var/app/com.valvesoftware.Steam/.steam/root",
    ]

    steamapps_dirs: list[Path] = []
    for root in steam_roots:
        sa = root / "steamapps"
        if sa.exists():
            steamapps_dirs.append(sa)
            vdf = sa / "libraryfolders.vdf"
            if vdf.exists():
                try:
                    txt = vdf.read_text(encoding="utf-8", errors="ignore")
                    for p in re.findall(r'"path"\s+"([^"]+)"', txt):
                        extra = Path(p) / "steamapps"
                        if extra.exists() and extra not in steamapps_dirs:
                            steamapps_dirs.append(extra)
                except OSError:
                    pass

    for sa in steamapps_dirs:
        sims = sa / "common/The Sims 4"
        if sims.exists() and (sims / "Game").exists():
            return sims

    for sa in steamapps_dirs:
        sims = sa / "common/The Sims 4"
        if sims.exists():
            return sims

    return None