# === Stage 17: Недельный отчёт ===
# Project: WoodShop
from datetime import date


def _format_row(cells):
    return " | ".join(str(cell) for cell in cells)


def _format_header(header):
    return " | ".join(str(item).ljust(len(str(item)) + 2) for item in header)


def weekly_report(products, raw_materials, report_date=None):
    if report_date is None:
        report_date = date.today()
    header = [
        "Изделие",
        "Порода",
        "Объём",
        "Статус",
        "Заготовка",
        "Порода",
        "Объём",
        "Дата",
    ]
    lines = [_format_header(header)]
    lines.append("-" * len(lines[0]))

    for product in products:
        lines.append(
            _format_row(
                [
                    product.get("название", ""),
                    product.get("порода", ""),
                    product.get("объём", ""),
                    product.get("статус", ""),
                    "",
                    "",
                    "",
                    "",
                ]
            )
        )

    for material in raw_materials:
        lines.append(
            _format_row(
                [
                    "",
                    "",
                    "",
                    "",
                    material.get("название", ""),
                    material.get("порода", ""),
                    material.get("объём", ""),
                    material.get("дата", ""),
                ]
            )
        )

    lines.append("-" * len(lines[0]))
    lines.append(f"Отчёт за неделю: {report_date.isoformat()}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample_products = [
        {"название": "Стол", "порода": "дуб", "объём": "0.5 м³", "статус": "в работе"},
        {"название": "Стул", "порода": "берёза", "объём": "0.02 м³", "статус": "готов"},
    ]
    sample_raw_materials = [
        {"название": "Доска 1", "порода": "дуб", "объём": "0.3 м³", "дата": "2024-01-08"},
        {"название": "Доска 2", "порода": "берёза", "объём": "0.1 м³", "дата": "2024-01-09"},
    ]
    print(weekly_report(sample_products, sample_raw_materials))
