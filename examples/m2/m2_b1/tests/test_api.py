from collections.abc import AsyncIterator
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.config import Settings
from app.main import app


@pytest.fixture
async def client() -> AsyncIterator[AsyncClient]:
    """Передаёт запросы прямо приложению, чтобы тесты работали без запуска Uvicorn."""
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as api:
        yield api


async def test_health(client: AsyncClient) -> None:
    """Проверяет код ответа и формат сообщения о доступности приложения."""
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


async def test_source_is_optional(client: AsyncClient) -> None:
    """Проверяет, что источник виден только по явному запросу."""
    draft = {"id": 42, "text": "Нажмите «Забыли пароль?» на странице входа."}
    # Сначала запрашиваем источник, затем проверяем, что он исчез из следующих ответов.
    for query in ("?include_source=true", "", "?include_source=false"):
        response = await client.get("/drafts/42" + query)
        assert response.status_code == 200
        expected = (
            draft | {"source": "Инструкция поддержки"}
            if query.endswith("true")
            else draft
        )
        assert response.json() == expected


async def test_missing(client: AsyncClient) -> None:
    """Проверяет сообщение об отсутствии записи при корректном номере."""
    response = await client.get("/drafts/99")
    assert response.status_code == 404
    assert response.json() == {"detail": "Черновик не найден"}


@pytest.mark.parametrize(
    ("path", "location"),
    [
        ("/drafts/abc", ["path", "draft_id"]),
        ("/drafts/42?include_source=maybe", ["query", "include_source"]),
        # Неверный параметр отклоняется до поиска даже для отсутствующего черновика.
        ("/drafts/99?include_source=maybe", ["query", "include_source"]),
    ],
)
async def test_invalid(client: AsyncClient, path: str, location: list[str]) -> None:
    """Проверяет, что ошибка 422 указывает на нужное поле в пути или строке запроса."""
    response = await client.get(path)
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == location


async def test_docs(client: AsyncClient) -> None:
    """Сверяет коды ответа и расположение параметров в OpenAPI с контрактом маршрута."""
    assert "Swagger UI" in (await client.get("/docs")).text
    schema = (await client.get("/openapi.json")).json()
    operation = schema["paths"]["/drafts/{draft_id}"]["get"]
    assert {"200", "404", "422"} <= operation["responses"].keys()
    assert {p["name"]: p["in"] for p in operation["parameters"]} == {
        "draft_id": "path",
        "include_source": "query",
    }


def test_settings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Проверяет приоритет настроек, обработку пустого ключа и маскировку секрета."""
    # Временная папка изолирует тест от личного .env разработчика.
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("APP_NAME", raising=False)
    monkeypatch.delenv("MODEL_API_KEY", raising=False)
    assert Settings().app_name == "Черновики поддержки"
    Path(".env").write_text("APP_NAME=Стажировка\nMODEL_API_KEY=\n", encoding="utf-8")
    assert Settings().app_name == "Стажировка"
    assert Settings().model_api_key is None
    monkeypatch.setenv("APP_NAME", "Практика")
    monkeypatch.setenv("MODEL_API_KEY", "test-only")
    assert Settings().app_name == "Практика"
    assert "test-only" not in repr(Settings())
