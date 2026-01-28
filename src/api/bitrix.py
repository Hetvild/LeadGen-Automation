import os
from typing import Any, Dict

from dotenv import load_dotenv

from config import USER_AGENT, logger
from core.rest_repo import rest_repository

load_dotenv()

BITRIX_URL = os.getenv("BITRIX_URL")
BITRIX_TOKEN = os.getenv("BITRIX_TOKEN")
BITRIX_USER_ID = os.getenv("BITRIX_USER_ID")


def create_bitrix_lead(data: Dict[Any, Any]):
    """
    Функция создает ЛИД в Битрикс24
    :return:
    """

    url = f"{BITRIX_URL}/{BITRIX_USER_ID}/{BITRIX_TOKEN}/crm.lead.add.json"

    payload = data
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}

    response = rest_repository.post(url=url, json=payload, headers=headers)
    logger.debug(response)
