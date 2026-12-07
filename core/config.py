# core/config.py 
import json
from pathlib import Path
import sys
from pathlib import Path

def _base_dados() -> Path:
    if getattr(sys, 'frozen', False):
        base = Path.home() / "AppData" / "Roaming" / "DLC-Unlocker"
    else:
        base = Path(__file__).resolve().parent.parent
    base.mkdir(parents=True, exist_ok=True)
    return base

PASTA_CONFIG   = _base_dados() / "configs"
ARQUIVO_CONFIG = PASTA_CONFIG / "config.json"
PASTA_PADRAO   = Path.home() / "Downloads" / "DLCs"


def carregar_config() -> dict:
    PASTA_CONFIG.mkdir(parents=True, exist_ok=True)
    if ARQUIVO_CONFIG.exists():
        try:
            with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as f:
                dados = json.load(f)
            dados.setdefault("pasta_downloads", str(PASTA_PADRAO))
            return dados
        except (json.JSONDecodeError, OSError):
            pass
    return {"pasta_downloads": str(PASTA_PADRAO), "tema": "black"}


def salvar_config(config: dict) -> None:
    PASTA_CONFIG.mkdir(parents=True, exist_ok=True)
    with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)