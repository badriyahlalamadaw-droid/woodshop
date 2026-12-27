# === Stage 23: Сравнение периодов ===
# Project: WoodShop
from dataclasses import dataclass


@dataclass(frozen=True)
class PeriodKey:
    name: str
    value: float


@dataclass(frozen=True)
class Period:
    start: str
    end: str
    keys: tuple


def compare_periods(first: Period, second: Period) -> dict:
    result = {}
    for key in first.keys:
        first_value = first.keys_by_name.get(key.name, key.value)
        second_value = second.keys_by_name.get(key.name, key.value)
        delta = first_value - second_value
        result[key.name] = {
            "first": first_value,
            "second": second_value,
            "delta": delta,
            "better_first": delta >= 0,
        }
    return result
