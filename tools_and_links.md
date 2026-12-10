# Полезные инструменты и ссылки

Материалы для второго потока курса Нетологии «AI-разработчик: от API до агентов».

Обновлено 10 декабря 2026 года.

[Стек по модулям курса](#стек-по-модулям-курса) · [Локальные проверки API](#локальные-проверки-api) · [AI-ассистенты](#ai-ассистенты-для-разработки)

## Что желательно установить

1. Установить `Python`, `Git`, IDE или редактор кода (`PyCharm` в приоритете, можно `VS Code`), `Docker`, `Ollama`.
2. Проверить, что открывается терминал и работают команды из раздела [«Что проверить после установки»](#что-проверить-после-установки).
3. Завести аккаунт на GitHub.
4. Для практики с облачными моделями подготовить [один API-ключ](#api-ключ-для-облачных-моделей).

## Что установить и зачем

### Python

Основной язык. На нем будут собраны CLI-утилиты, API-интеграции, FastAPI-сервисы, RAG и агенты.

Выбирайте версию Python по README и `requires-python` в `pyproject.toml` конкретного примера. Для многих учебных сервисов подойдёт Python 3.12. [Скачать Python](https://www.python.org/downloads/)

### Git

Нужен для работы с репозиториями, домашними заданиями и дипломным проектом.

- Скачать: [Git](https://git-scm.com/downloads)

### GitHub

Нужен для доступа к репозиториям и работы с кодом через Git.

- Зарегистрироваться: [GitHub](https://github.com/)

### PyCharm

Предпочтительная IDE, особенно если вы планируете много работать с Python, FastAPI, отладкой и дипломным проектом. Удобно управлять виртуальным окружением, запуском, структурой проекта и навигацией по коду.

- Скачать: [PyCharm](https://www.jetbrains.com/pycharm/download/)

### VS Code

Подходит для работы с Python, Docker и учебными API, если вы уже пользуетесь этим редактором.

- Скачать: [Visual Studio Code](https://code.visualstudio.com/download)

### Docker Desktop

Понадобится для запуска сервисов и инфраструктуры: контейнеров, баз данных, локального окружения проекта.

- Скачать: [Docker Desktop](https://www.docker.com/products/docker-desktop/)

### Ollama

Нужен для запуска локальных моделей.

- Сайт: [Ollama](https://ollama.com/)
- Документация: [Ollama Docs](https://docs.ollama.com/)

## Что желательно подготовить дополнительно

### API-ключ для облачных моделей

На курсе мы будем работать с ИИ API, поэтому заранее подготовьте хотя бы один ключ:

- [Groq Console](https://console.groq.com/) — API для LLM. Квоты по моделям указаны в [документации Groq](https://console.groq.com/docs/rate-limits)
- [OpenAI Platform](https://platform.openai.com/)
- [OpenRouter](https://openrouter.ai/)
- [Yandex AI Studio](https://aistudio.yandex.ru/ru/docs/) — доступ к YandexGPT и другим моделям через API
- [GigaChat API](https://giga.chat/) — API-модели от Сбера для чата, генерации текста и других ИИ-задач

Для старта достаточно одного провайдера. Перед регистрацией проверьте доступность в вашем регионе, тарифы и лимиты выбранной модели. Для локальной практики можно использовать Ollama с локальной моделью без облачного API-ключа. Храните ключи в переменных окружения или локальном `.env` и исключите этот файл из Git.

### Локальные проверки API

- [OpenAI API Server via Codex](https://github.com/hotchpotch/openai-api-server-via-codex) — неофициальный локальный OpenAI-совместимый сервер для ручной проверки запросов из учебного приложения. Требует входа в Codex через ChatGPT и отправляет запросы в облако Codex. Расходуется квота Codex по вашему плану. Отдельной тарификации токенов через OpenAI Platform при этом нет. После запуска можно указать SDK адрес `http://127.0.0.1:18080/v1`. Сверяйте поддерживаемые операции с README проекта.
- Для повторяемых автоматических тестов используйте `pytest` и подменяйте ответы модели, как в учебных примерах. С `httpx.ASGITransport` можно вызвать FastAPI внутри тестового процесса, а с `httpx.MockTransport` — вернуть заранее заданный ответ внешнего API. [HTTPX Transports](https://www.python-httpx.org/advanced/transports/)

## Что проверить после установки

Откройте терминал и убедитесь, что команды ниже запускаются без ошибок:

```bash
python --version
git --version
docker --version
docker compose version
ollama --version
```

Если команда `python` отсутствует, попробуйте `python3 --version` на macOS или Linux либо `py --version` на Windows. Команда `docker info` проверяет доступность Docker Engine. При установке через Docker Desktop для этой проверки запустите приложение.

## Полезные ссылки

### Полезные веб-инструменты для знакомства с моделями

Эти сервисы могут быть полезны, если вы хотите быстро посмотреть, как ведут себя разные модели в браузере.

Международные сервисы:

- [DeepSeek Chat](https://chat.deepseek.com/) — чат с моделями DeepSeek, удобно для быстрых экспериментов и сравнения ответов
- [Kimi](https://www.kimi.com/) — веб-чат с ИИ-моделью Kimi, полезен для повседневных задач и тестирования промптов
- [Claude](https://claude.ai/) — чат с моделью от Anthropic, интересен для сравнения с OpenAI и другими LLM
- [ChatGPT](https://chatgpt.com/) — официальный чат от OpenAI, полезен для знакомства с моделями GPT и их поведением

Варианты для российского сегмента:

- [GigaChat](https://giga.chat/) — российская LLM-платформа от Сбера, подходит для знакомства с локальными сценариями и API
- [Yandex AI Studio](https://aistudio.yandex.ru/ru/docs/) — облачная платформа с YandexGPT и другими моделями

### Онлайн-токенайзеры

Эти сервисы помогают быстро проверить, как текст разбивается на токены и примерно оценить размер запроса к модели.

- [OpenAI Tokenizer](https://platform.openai.com/tokenizer) — официальный токенайзер OpenAI для быстрой проверки текста
- [Tiktokenizer](https://tiktokenizer.vercel.app/) — удобный веб-интерфейс для оценки токенов в моделях OpenAI
- [Claude Token Counting API](https://platform.claude.com/docs/en/build-with-claude/token-counting) — подсчёт входных токенов Claude через API

### Prompt engineering и evaluation

- [OpenAI Prompting](https://developers.openai.com/api/docs/guides/prompting) — рекомендации по промптам. Для учебных проектов храните промпты в коде и версионируйте их в Git.
- [OpenAI Reasoning Best Practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices) — рекомендации для reasoning-моделей.
- [Claude Prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — примеры инструкций, few-shot и XML-разметки для Claude.
- [OpenAI Playground](https://platform.openai.com/playground) — ручная проверка промптов и параметров моделей.
- [OpenAI Prompt Generation](https://developers.openai.com/api/docs/guides/prompt-generation) — подготовка черновика промпта в Playground.
- [Claude Develop Tests](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) — критерии успеха и тест-кейсы для оценки ответов.
- [Jinja2](https://jinja.palletsprojects.com/) — шаблоны для промптов с переменными.
- [Promptfoo](https://www.promptfoo.dev/docs/getting-started/) — повторяемые прогоны тестовых кейсов для промптов, моделей и RAG. Для старых примеров на OpenAI Evals API есть [руководство по миграции](https://developers.openai.com/api/docs/guides/evals). API и панель Evals закрылись 30 ноября 2026 года.

### Полезные статьи по prompting

- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) — классическая статья Wei et al. про chain-of-thought prompting
- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — статья Brown et al. про few-shot learning в GPT-3

### Observability и мониторинг LLM

Инструменты для отладки, трейсинга и мониторинга LLM-приложений в продакшене. Позволяют видеть, что происходит внутри цепочки вызовов: промпты, ответы, tool calls, шаги RAG.

- [Arize Phoenix](https://arize.com/docs/phoenix) — платформа с открытым исходным кодом для трейсинга на базе OpenTelemetry, оценки ответов и отладки RAG и агентов. Поддерживает локальное развёртывание.
- [Arize AX](https://arize.com/) — enterprise-платформа для мониторинга LLM и ML-моделей в продакшене. Алерты, дашборды, анализ дрифта
- [Arize Phoenix на GitHub](https://github.com/Arize-ai/phoenix) — исходный код Phoenix, удобно для self-hosted установки и контрибуции

### AI-ассистенты для разработки

Инструменты, которые помогают писать код, отлаживать и работать с проектами прямо из терминала или IDE.

- [Claude Code](https://code.claude.com/docs/en/overview) — CLI-ассистент от Anthropic. Работает прямо в терминале: читает файлы, пишет код, запускает команды, делает коммиты. Понимает контекст всего проекта
- [OpenAI Codex CLI](https://github.com/openai/codex) — аналогичный CLI-инструмент от OpenAI. Работает в терминале, поддерживает автономное выполнение задач с кодом
- [Superpowers](https://github.com/obra/superpowers) — фреймворк агентных навыков для AI-ассистентов. Добавляет структурированный процесс разработки: TDD, систематический дебаг, code review. Работает с Claude Code, Cursor, GitHub Copilot CLI
- [Context7](https://github.com/upstash/context7) — MCP-сервер и веб-сервис, который подтягивает актуальную документацию библиотек прямо в контекст AI-ассистента. Полезно, когда модель «галлюцинирует» устаревшие API
- [Grill Me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) — навык Matt Pocock для проверки идеи или плана. Ассистент задаёт уточняющие вопросы о требованиях, ограничениях и спорных решениях. При выборочной установке нужны `grill-me` и вызываемый им `grilling`. Для установки сборки под свой редактор или CLI см. [инструкции автора](https://github.com/mattpocock/skills#1-get-the-skills).

### Инструменты для конвертации файлов в Markdown

Бесплатные инструменты, которые пригодятся на курсе для подготовки документов, инструкций, базы знаний и данных для LLM.

- [MarkItDown](https://github.com/microsoft/markitdown) — универсальный open-source инструмент для конвертации `pdf`, `docx`, `pptx`, `xlsx`, `html` и других форматов в Markdown
- [Docling](https://docling-project.github.io/docling/reference/cli/) — open-source инструмент для качественного разбора документов, особенно полезен для сложных `PDF` и подготовки данных для RAG
- [PyMuPDF4LLM](https://github.com/pymupdf/pymupdf4llm) — специализированная open-source библиотека для конвертации `PDF` в Markdown, чанкинга и OCR-сценариев
- [Pandoc](https://pandoc.org/) — бесплатный универсальный конвертер документов и разметки, особенно полезен для `docx`, `html`, `odt`, `epub` и других текстовых форматов
- [markdownify](https://github.com/matthewwithanm/python-markdownify) — легкая бесплатная библиотека для конвертации `HTML` в Markdown

### Python-библиотеки для токенизации и LLM

Если хочется не только смотреть токены в браузере, но и считать их прямо в коде, пригодятся такие библиотеки:

- [tiktoken](https://github.com/openai/tiktoken) — популярная библиотека Python для подсчета токенов в моделях OpenAI
- [transformers](https://github.com/huggingface/transformers) — большая библиотека Hugging Face с токенайзерами и моделями
- [tokenizers](https://github.com/huggingface/tokenizers) — быстрые токенайзеры от Hugging Face, удобно для работы с текстом и своими пайплайнами

### Python-инструменты для учебных проектов

- [uv](https://docs.astral.sh/uv/concepts/projects/sync/) — управление окружением и зависимостями. Если в примере есть `uv.lock`, используйте `uv sync --locked`. Для примеров с `poetry.lock` следуйте инструкциям проекта.
- [Ruff](https://docs.astral.sh/ruff/) — проверка и форматирование Python-кода.
- [FastAPI](https://fastapi.tiangolo.com/tutorial/) — создание HTTP API для учебных LLM-сервисов.
- [pydantic-settings](https://fastapi.tiangolo.com/advanced/settings/) — типизированная конфигурация сервиса из переменных окружения.

### Python-библиотеки для API-интеграций и инфраструктуры

Здесь собраны библиотеки, которые часто нужны для практических LLM-интеграций: работа с `.env`, retry-логика, кеш и логирование.

- [python-dotenv](https://github.com/theskumar/python-dotenv) — библиотека для загрузки переменных окружения из `.env` файлов
- [Tenacity](https://tenacity.readthedocs.io/) — библиотека для retry-логики: повторные попытки, exponential backoff и гибкие правила обработки ошибок
- [redis-py](https://github.com/redis/redis-py) — Python-клиент для Redis, полезен для кеша, хранения состояний и ускорения повторных запросов
- [Loguru](https://github.com/Delgan/loguru) — удобная библиотека для логирования с более простым API, чем стандартный `logging`

### Документация по API и SDK

- [OpenAI Responses API](https://developers.openai.com/api/docs/guides/migrate-to-responses) — отправная точка для новых интеграций с OpenAI. Chat Completions по-прежнему поддерживается. Assistants API закрыли 26 августа 2026 года. Для старых примеров есть [руководство по миграции](https://developers.openai.com/api/docs/assistants/migration).
- [Ollama и совместимость с OpenAI API](https://docs.ollama.com/api/openai-compatibility) — подключение OpenAI SDK к локальной модели. Перед переносом примера проверьте поддерживаемые эндпоинты и параметры.
- [OpenAI Chat Completions](https://developers.openai.com/api/reference/resources/chat) — справочник для примеров, которые используют `chat.completions`.
- [OpenAI Python SDK](https://github.com/openai/openai-python) — официальная Python-библиотека для работы с OpenAI API
- [Anthropic API Docs](https://platform.claude.com/docs/en/api/messages) — документация по Messages API от Anthropic (Claude)
- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) — официальная Python-библиотека для работы с Claude API
- [OpenRouter Docs](https://openrouter.ai/docs/quickstart) — документация и быстрый старт с OpenRouter API
- [GigaChat API Docs](https://developers.sber.ru/docs/ru/gigachat/api/reference/rest/gigachat-api) — документация по API GigaChat от Сбера

### RAG и агенты

- [Qdrant](https://qdrant.tech/documentation/quickstart/) — локальный старт с векторной базой для поиска по документам.
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) — оркестрация агентов и многошаговых процессов с состоянием.
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) — открытый протокол подключения внешних инструментов и источников данных к AI-приложениям.

## Стек по модулям курса

Подборка по программе занятий и зависимостям учебных примеров. Устанавливайте библиотеки по README конкретной практики и её lock-файлу.

| Модуль | Что пригодится для практики |
| --- | --- |
| 1. Модели и локальный запуск | [Ollama Python](https://github.com/ollama/ollama-python) для локальных запросов. [Hugging Face Hub](https://huggingface.co/docs/huggingface_hub/index), [Transformers](https://huggingface.co/docs/transformers/index) и [Datasets](https://huggingface.co/docs/datasets/index) для моделей и датасетов из примеров. |
| 2. FastAPI и интеграция LLM | FastAPI, [Uvicorn](https://uvicorn.dev/), [Pydantic](https://docs.pydantic.dev/latest/) и `pydantic-settings` для учебного HTTP-сервиса. OpenAI Python SDK для запросов к модели. Redis и Tenacity для кеширования и повторных попыток. [pytest](https://docs.pytest.org/en/stable/), [pytest-asyncio](https://pytest-asyncio.readthedocs.io/en/stable/) и [HTTPX](https://www.python-httpx.org/) для проверок API. |
| 3. Production-архитектура | [Docker Compose](https://docs.docker.com/compose/) для запуска сервисов, [structlog](https://www.structlog.org/en/stable/) для структурированных логов, Arize Phoenix и [OpenInference](https://github.com/Arize-ai/openinference) для трассировки. [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) для примера подключения инструментов. |
| 4. Telegram-боты | [Telegram Bot API](https://core.telegram.org/bots/api) и [aiogram](https://docs.aiogram.dev/en/latest/) для бота. [FFmpeg](https://ffmpeg.org/) для обработки голосовых сообщений. [PostgreSQL](https://www.postgresql.org/docs/), [SQLAlchemy](https://docs.sqlalchemy.org/en/20/), [asyncpg](https://magicstack.github.io/asyncpg/current/) и [Alembic](https://alembic.sqlalchemy.org/en/latest/) для хранения данных и миграций. |
| 5. Векторный поиск и RAG | Qdrant и [qdrant-client](https://github.com/qdrant/qdrant-client) для практики поиска. [pgvector](https://github.com/pgvector/pgvector) для отдельного SQL-эксперимента, [Pinecone](https://docs.pinecone.io/) для сравнения. [Sentence Transformers](https://www.sbert.net/) для эмбеддингов, [LlamaIndex](https://docs.llamaindex.ai/en/stable/) для индексации и сборки RAG, [pypdf](https://pypdf.readthedocs.io/en/stable/) и [python-docx](https://python-docx.readthedocs.io/en/latest/) для учебных загрузчиков. [RAGAS](https://docs.ragas.io/en/stable/) для оценки качества поиска и ответов. |
| 6. Агенты | [LangChain](https://docs.langchain.com/oss/python/langchain/overview) и LangGraph для интеграции модели и оркестрации шагов. [Хранилища контрольных точек LangGraph](https://docs.langchain.com/oss/python/langgraph/checkpointers) для сохранения состояния в SQLite или PostgreSQL, [LangGraph Supervisor](https://github.com/langchain-ai/langgraph-supervisor-py) для учебного примера с несколькими агентами. [A2A Python SDK](https://github.com/a2aproject/a2a-python) для отдельной демонстрации обмена между агентами. |

## Цены и сравнения моделей

- [OpenAI Pricing](https://developers.openai.com/api/docs/pricing) — актуальные цены на модели и API OpenAI
- [Anthropic Pricing](https://platform.claude.com/docs/en/about-claude/pricing) — актуальные цены на модели Claude
- [OpenRouter Models](https://openrouter.ai/models) — каталог моделей с ценами и сравнением на OpenRouter
