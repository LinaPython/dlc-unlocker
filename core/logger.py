
# core/logger.py

import logging
import sys
from pathlib import Path


def _pasta_logs() -> Path:
    if getattr(sys, "frozen", False):
        base = (
            Path.home()
            / "AppData"
            / "Roaming"
            / "DLC-Unlocker"
            / "logs"
        )
    else:
        base = Path(__file__).resolve().parent.parent / "logs"

    base.mkdir(parents=True, exist_ok=True)
    return base


_PASTA_LOGS = _pasta_logs()


def _setup() -> logging.Logger:
    _PASTA_LOGS.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("dlc_unlocker")

    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    fh = logging.FileHandler(
        _PASTA_LOGS / "dlc_unlocker.log",
        encoding="utf-8"
    )

    fh.setFormatter(
        logging.Formatter(
            "[%(asctime)s] %(levelname)s — %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
    )

    logger.addHandler(fh)

    return logger


log = _setup()


def escrever_log(mensagem: str) -> None:
    log.info(mensagem)
