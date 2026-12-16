"""Отчёт по сохранённым измерениям бенчмарка."""

from collections import Counter
import json
from pathlib import Path

from xlsxwriter import Workbook


def _status(row: dict) -> str:
    if not row["completed"]:
        return "Не завершён"
    if row["phase"] != "steady":
        return "Вне оценки"
    if not row["format_valid"]:
        return "Ошибка формата"
    return "Верно" if row["passed"] else "Ошибка в полях"


def write_report(path: Path, summary: list[dict], rows: list[dict], tasks: list[dict]) -> None:
    # Ответы модели и тексты заданий могут начинаться со знака равенства или URL.
    with Workbook(path) as book:
        def style(**options):
            return book.add_format({"font_name": "Helvetica Neue", "font_size": 10,
                                    "valign": "vcenter", "font_color": "#18354A", **options})

        title = style(font_size=14, bold=True, bottom=1, bottom_color="#AFC7D1")
        note = style(italic=True, font_color="#416477")
        header = style(bold=True, align="center", text_wrap=True, bg_color="#F2F2F2")
        body = style(text_wrap=True)
        number = style(num_format="0.000")
        percent = style(num_format="0.0%", bold=True, bg_color="#DCF3EF")
        cost = style(num_format="0.000000")

        def sheet(name, heading, widths):
            ws = book.add_worksheet(name)
            ws.add_write_handler(str, type(ws).write_string)
            ws.hide_gridlines(2)
            ws.set_landscape()
            ws.fit_to_pages(1, 0)
            ws.set_margins(0.25, 0.25, 0.25, 0.25)
            ws.set_column(0, 0, 2)
            for col, width in enumerate(widths, 1):
                ws.set_column(col, col, width, body)
                ws.write_blank(1, col, None, title)
            ws.set_row(1, 24)
            ws.write(1, 1, heading, title)
            ws.write(2, 1, name, note)
            return ws

        def headings(ws, index, labels):
            ws.set_row(index, 34)
            ws.write_row(index, 1, labels, header)

        totals = sheet("Сводка", "Результаты проверки моделей", [28, 15, 16, 15, 16, 17, 17, 17])
        totals.write("B5", "В оценку входят только попытки steady. Подготовка включает probe и warmup.", note)
        headings(totals, 5, ["Модель", "Всего вызовов", "Подготовка", "Попытки steady",
                             "Завершено", "Верно", "Качество", "Доля завершённых"])
        counts = Counter(r["model"] for r in rows)
        metrics = {s["model"]: s for s in summary}
        second = 9 + len(counts)
        totals.write(second - 1, 1, "Скорость и стоимость попыток steady. Пустые ячейки означают отсутствие данных.", note)
        headings(totals, second, ["Модель", "Медиана TTFT, с", "Медиана ответа, с", "P95 ответа, с",
                                  "Скорость, токенов/с", "Генерация, токенов/с",
                                  "Известная сумма, USD", "С ценой / попытки"])
        for i, model in enumerate(sorted(counts)):
            s = metrics.get(model, {})
            attempts = s.get("attempts", 0)
            n = 7 + i
            totals.write_row(n - 1, 1, [model, counts[model], counts[model] - attempts, attempts,
                                        s.get("completed", 0), s.get("passed", 0)])
            if not attempts:
                continue
            totals.write_formula(f"H{n}", f'=IFERROR(G{n}/E{n},"n.a.")', percent, s["quality"])
            totals.write_formula(f"I{n}", f'=IFERROR(F{n}/E{n},"n.a.")', percent, s["completion_rate"])
            line = second + 1 + i
            totals.write(line, 1, model)
            totals.write_row(line, 2, [s["median_ttft_s"], s["median_total_s"], s["p95_total_s"],
                                       s["effective_output_tok_s"], s["engine_output_tok_s"]], number)
            totals.write(line, 7, s["known_model_cost_usd"], cost)
            totals.write(line, 8, s["cost_coverage"])

        calls = sheet("Вызовы", "Журнал запросов к моделям",
                      [26, 14, 13, 16, 23, 23, 23, 15, 15, 48, 64, 38, 16, 16, 17])
        headings(calls, 4, ["Модель", "Этап", "Прогон", "Задача", "Результат", "Эталон", "Ответ",
                            "TTFT, с", "Всего, с", "Текст задачи", "Полный ответ модели", "Ошибка",
                            "Входные токены", "Выходные токены", "Сумма, USD"])
        calls.freeze_panes(5, 3)
        calls.repeat_rows(0, 4)
        calls.autofilter(4, 1, 4 + len(rows), 15)
        by_id = {t["id"]: t for t in tasks}

        def fields(ticket):
            order = ticket["order_id"]
            return f'{ticket["category"]}\n{order if order is not None else "null"}'

        for i, row in enumerate(rows, 5):
            task = by_id[row["task_id"]] if row["phase"] == "steady" else None
            answer = fields(json.loads(row["text"])) if row.get("format_valid") else None
            calls.write_row(i, 1, [row["model"], row["phase"], row["trial"], row["task_id"],
                                   _status(row), fields(task["expected"]) if task else None, answer])
            calls.write_row(i, 8, [row["ttft_s"], row["total_s"]], number)
            calls.write_row(i, 10, [task["text"] if task else None, row["text"], row["error"],
                                    row["input_tokens"], row["output_tokens"]])
            calls.write(i, 15, row["model_cost_usd"], cost)
        for label, color in [("Ошибка", "#FCE2DB"), ("Не завершён", "#FCE2DB"),
                             ("Вне оценки", "#E6EDF3"), ("Верно", "#DCF3EF")]:
            calls.conditional_format(5, 5, 4 + len(rows), 5, {
                "type": "text", "criteria": "containing", "value": label,
                "format": book.add_format({"bg_color": color}),
            })
