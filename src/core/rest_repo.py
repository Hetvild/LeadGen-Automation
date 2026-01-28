from typing import Any, Dict, Optional

import requests

from config import logger


class RestRepository:
    """
    Репозиторий для работы отправки запросов во внешние API
    """

    def __init__(self, timeout: int = 30, headers: Optional[Dict[str, str]] = None):
        self.timeout = timeout
        self.session = requests.Session()
        if headers:
            self.session.headers.update(headers)

    def _send_request(
        self,
        method: str,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Optional[Dict[str, Any]]:
        """
        Отправка запросов к внешним API
        Инкапсулирует логику HTTP-запроса (принцип единой ответственности).
        :return:
        """
        # Формируем итоговые заголовки: базовые + переопределённые
        all_headers = self.session.headers.copy()
        if headers:
            all_headers.update(headers)  # переопределяем / добавляем

        try:
            response = self.session.request(
                url=url,
                method=method,
                params=params,
                json=json,
                data=data,
                headers=all_headers,
                timeout=self.timeout,
            )
            response.raise_for_status()
            return response.json()

        except requests.Timeout:
            logger.error("Превышен timeout")
        except requests.RequestException as e:
            logger.error(f"Ошибка: {e}, статус ответа: {e.response.status_code}")
        except ValueError as e:
            logger.error(f"Invalid JSON response: {e}")

        return None

    def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Optional[Dict[str, Any]]:
        """Отправить GET-запрос"""
        return self._send_request("GET", url, params, headers=headers)

    def post(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Optional[Dict[str, Any]]:
        """Отправить POST-запрос"""
        return self._send_request(
            "POST", url, params=params, json=json, data=data, headers=headers
        )


rest_repository = RestRepository(timeout=30)
