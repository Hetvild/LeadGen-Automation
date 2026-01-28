import os

from dotenv import load_dotenv

from config import USER_AGENT
from core.rest_repo import rest_repository

load_dotenv()

ENTERPRISE_URL = os.getenv("ENTERPRISE_URL").rstrip("/")
ENTERPRISE_TOKEN = os.getenv("ENTERPRISE_TOKEN")

if not ENTERPRISE_URL or not ENTERPRISE_TOKEN:
    raise ValueError("Please set ENTERPRISE_URL and ENTERPRISE_TOKEN")


def check_inn(inn: str) -> str | None:
    """
    Функция выполняет запрос в 1С для проверки наличия организации по ИНН
    :param inn:
    :return:
    """
    # Формируем строку URL обязательно через f строки из-за особенности работы 1С oData
    url = f"{ENTERPRISE_URL}/odata/standard.odata/Catalog_Контрагенты?$format=json&$select=ИНН&$filter=ИНН eq '{inn}'"

    headers = {
        "User-Agent": USER_AGENT,
        "Authorization": f"Basic {ENTERPRISE_TOKEN}",
    }

    response = rest_repository.get(url=url, headers=headers)
    # logger.debug(f"Ответ при выполнении запроса: {response}")
    check = response.get("value")

    # Проверяем, если из 1С вернулся пустой ответ, значит контрагент в 1С не найден и возвращаем не найденный ИНН
    if len(check) == 0:
        return inn
    return None
