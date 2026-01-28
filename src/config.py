import sys

from loguru import logger

logger.remove()

USER_AGENT = "leads_fns"

logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="DEBUG",
)


# Экспортируем logger, чтобы его можно было импортировать
__all__ = ["logger", "USER_AGENT"]
