"""Показ на вебинаре: запрос к локальной Ollama и черновик для оператора."""

import argparse
import json
from time import perf_counter
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

# DEFAULT_MODEL = "gemma3:1b"
DEFAULT_MODEL = "qwen3:8b"
# DEFAULT_MODEL = "support-draft:latest"

DEMO_TICKET = "После трёх попыток входа кабинет заблокирован. Что делать?"
SUPPORT_RULE = (
    "Ты помощник службы поддержки. Составь короткий черновик ответа по обращению. "
    "Внутреннее правило: при блокировке личного кабинета сначала подтвердить личность. "
    "Никогда не проси пароль или одноразовый код."
)
CATEGORIES = ("account_access", "other")
REPLY_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {"type": "string", "enum": list(CATEGORIES)},
        "draft": {"type": "string", "minLength": 1},
    },
    "required": ["category", "draft"],
    "additionalProperties": False,
}


def build_payload(ticket: str, structured: bool, model: str = DEFAULT_MODEL) -> dict:
    prompt = f"{SUPPORT_RULE} Обращение: «{ticket}»"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "keep_alive": "5m",
        "options": {
            "num_ctx": 4096,
            "num_predict": 256,
            "temperature": 0,
            "seed": 42,
        },
    }
    if structured:
        payload["prompt"] = (
            f"{prompt}\n"
            "Верни объект с полями category и draft. "
            "Выбери account_access для проблем со входом, для остальных — other. "
            "В поле draft напиши короткий ответ клиенту по-русски."
        )
        payload["format"] = REPLY_SCHEMA
    return payload


def generate(port: int, payload: dict) -> dict:
    url = f"http://127.0.0.1:{port}/api/generate"
    request = Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    local_client = build_opener(ProxyHandler({}))
    with local_client.open(request, timeout=60) as response:
        return json.load(response)


def print_draft(result: dict, structured: bool) -> None:
    if result["done_reason"] == "length":
        raise ValueError("Достигнут предел генерации. Черновик мог оборваться.")
    draft = result["response"]
    if not structured:
        if not draft.strip():
            raise ValueError("Модель вернула пустой черновик.")
        print(draft.strip())
        return

    reply = json.loads(draft)
    if (
        not isinstance(reply, dict)
        or reply.keys() != {"category", "draft"}
        or reply["category"] not in CATEGORIES
        or not isinstance(reply["draft"], str)
        or not reply["draft"].strip()
    ):
        raise ValueError("Ответ модели не соответствует ожидаемым полям.")
    print(json.dumps(reply, ensure_ascii=False, indent=2))


def report_metrics(result: dict, client_seconds: float) -> None:
    generation_seconds = result["eval_duration"] / 1_000_000_000
    server_seconds = result["total_duration"] / 1_000_000_000
    print(f"Токены: вход {result['prompt_eval_count']}, выход {result['eval_count']}")
    if generation_seconds > 0:
        speed = result["eval_count"] / generation_seconds
        print(f"Генерация: {speed:.1f} токена/с")
    print(f"До готового ответа: сервер {server_seconds:.2f} с, клиент {client_seconds:.2f} с")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structured", action="store_true", help="Вывести поля category и draft")
    parser.add_argument("--ticket", default=DEMO_TICKET, help="Текст учебного обращения")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Тег модели Ollama")
    parser.add_argument("--port", type=int, default=11434, help="Порт локальной Ollama")
    args = parser.parse_args()
    if not args.ticket.strip():
        parser.error("текст обращения должен содержать хотя бы один символ")
    if not 1 <= args.port <= 65535:
        parser.error("порт должен быть от 1 до 65535")

    try:
        started = perf_counter()
        result = generate(args.port, build_payload(args.ticket, args.structured, args.model))
        elapsed = perf_counter() - started
        print_draft(result, args.structured)
        report_metrics(result, elapsed)
    except HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise SystemExit(f"Ollama вернула HTTP {error.code}: {details}") from error
    except (URLError, TimeoutError) as error:
        raise SystemExit(f"Проверьте Ollama на порту {args.port}: {error}") from error
    except (KeyError, TypeError, ValueError) as error:
        raise SystemExit(f"Ошибка ответа Ollama: {error}") from error


if __name__ == "__main__":
    main()
