# === Stage 12: Быстрые фильтры ===
# Project: WoodShop
from datetime import datetime, timedelta


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError("Неверный формат даты: %r" % value)


def _today():
    return datetime.now().date()


def filter_by_date(records, field, date_value):
    parsed = _parse_date(date_value)
    parsed_date = parsed.date()
    result = []
    for record in records:
        record_date = _parse_date(record.get(field))
        if record_date.date() == parsed_date:
            result.append(record)
    return result


def filter_today(records, field="date"):
    return filter_by_date(records, field, _today())


def filter_this_week(records, field="date"):
    start = _today() - timedelta(days=_today().weekday())
    end = start + timedelta(days=6)
    return [
        record
        for record in records
        if start <= _parse_date(record.get(field)).date() <= end
    ]


def filter_expired(records, field="date"):
    return [
        record
        for record in records
        if _parse_date(record.get(field)).date() < _today()
    ]


if __name__ == "__main__":
    demo = [
        {"name": "Доска А", "date": "2024-06-01"},
        {"name": "Доска Б", "date": "2024-06-10"},
        {"name": "Доска В", "date": "2024-06-15"},
    ]
    print(filter_today(demo))
    print(filter_this_week(demo))
    print(filter_expired(demo))
