from fastapi import FastAPI

from app.core.config import Settings
from app.routers.drafts import router

# Настройки читаются при загрузке модуля. После правки .env сервер нужно перезапустить.
settings = Settings()
app = FastAPI(title=settings.app_name)
app.include_router(router)


@app.get("/health")
def health() -> dict[str, str]:
    """Возвращает статус приложения. Доступность внешних сервисов не проверяет."""
    return {"status": "ok"}
