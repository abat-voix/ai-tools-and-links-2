# Блок 1.3. Локальный запуск моделей через Ollama

[Код демонстрации](support_demo.py) отправляет учебное обращение в локальную Ollama и выводит черновик ответа и метрики генерации. Флаг `--structured` запрашивает JSON и проверяет поля `category` и `draft`.

## Окружение

Установите Python 3 и [Ollama](https://ollama.com/download). Запустите приложение Ollama либо выполните `ollama serve` в отдельном терминале, если сервис ещё не запущен. Команды ниже выполняйте из каталога `examples/m1/m1_b3`.

На macOS и Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

В Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

[requirements.txt](requirements.txt) фиксирует отсутствие сторонних Python-пакетов. Для примера достаточно стандартной библиотеки.

## Запуск

```bash
ollama pull gemma3:1b
python support_demo.py --model gemma3:1b
python support_demo.py --model gemma3:1b --structured
```

В PowerShell без активации окружения запускайте команды через `.\.venv\Scripts\python.exe` вместо `python`. Для своего учебного обращения передайте `--ticket "Не получается войти в личный кабинет"`. Скрипт обращается к `127.0.0.1:11434` и не требует API-ключа. Если Ollama запущена на другом порту, укажите его через `--port`.

В коде вебинара модель по умолчанию — `qwen3:8b`. Чтобы использовать её, скачайте `ollama pull qwen3:8b` и запустите скрипт без `--model`.

## Модель с настройками из Modelfile

Когда `gemma3:1b` скачана, создайте учебный тег и откройте интерактивный диалог:

```bash
ollama create support-draft -f Modelfile
ollama run support-draft
```

[Modelfile](Modelfile) задаёт системную инструкцию, контекст и параметры генерации. Для сценария с заблокированным кабинетом введите «После трёх попыток входа кабинет заблокирован. Что делать?».

[Все блоки курса](../../README.md)
