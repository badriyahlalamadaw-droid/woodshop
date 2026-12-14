# === Stage 18: Серии по дням ===
# Project: WoodShop
from datetime import date, timedelta


def calculate_series_days(actions, start_date):
    """
    Расчёт серий подряд идущих дней с действиями над изделием.
    actions - список кортежей (day_offset, action_type, value)
    start_date - начальная дата date
    Возвращает список кортежей (date, action_type, value)
    """
    result = []
    for offset, action_type, value in actions:
        current_date = start_date + timedelta(days=offset)
        result.append((current_date, action_type, value))
    return result


def find_max_consecutive_days(result):
    """
    Нахождение максимальной серии подряд идущих дней.
    result - список кортежей (date, action_type, value)
    Возвращает кортеж (max_days, start_date, end_date) или (0, None, None)
    """
    if not result:
        return (0, None, None)

    max_days = 1
    current_days = 1
    max_start = result[0][0]
    max_end = result[0][0]
    current_start = result[0][0]
    current_end = result[0][0]

    for i in range(1, len(result)):
        prev_date = result[i - 1][0]
        curr_date = result[i][0]
        if curr_date == prev_date + timedelta(days=1):
            current_days += 1
            current_end = curr_date
            if current_days > max_days:
                max_days = current_days
                max_start = current_start
                max_end = current_end
        else:
            current_start = curr_date
            current_days = 1

    return (max_days, max_start, max_end)


def calculate_series_days_with_actions(
    product_name, start_date, actions,
    max_consecutive=True
):
    """
    Расчёт серий подряд идущих дней с действиями над изделием.
    product_name - название изделия
    start_date - начальная дата date
    actions - список кортежей (day_offset, action_type, value)
    max_consecutive - флаг, включать ли расчёт максимальной серии
    Возвращает словарь с результатами расчёта
    """
    calculated = calculate_series_days(actions, start_date)
    result = {
        "product_name": product_name,
        "start_date": start_date,
        "series": calculated,
        "total_days": len(calculated),
    }

    if max_consecutive:
        max_days, max_start, max_end = find_max_consecutive_days(calculated)
        result["max_consecutive_days"] = max_days
        result["max_start_date"] = max_start
        result["max_end_date"] = max_end

    return result


if __name__ == "__main__":
    demo_start = date(2024, 1, 1)
    demo_actions = [
        (0, "создание", "Тумба"),
        (2, "обрезка", "150x30x2000"),
        (3, "сверление", "4 отв"),
        (4, "шлифовка", "P180"),
        (5, "лакирование", "3 слоя"),
    ]
    demo_result = calculate_series_days_with_actions(
        "Тумба", demo_start, demo_actions
    )
    print(demo_result)
