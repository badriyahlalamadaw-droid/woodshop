# === Stage 22: Прогноз сроков ===
# Project: WoodShop
from datetime import datetime, timedelta
from statistics import mean


class Forecast:
    def __init__(self, intervals):
        self.intervals = intervals

    def forecast(self):
        if not self.intervals:
            return None
        return mean(self.intervals)


class Schedule:
    def __init__(self, base_date, forecast):
        self.base_date = base_date
        self.forecast = forecast

    def calculate(self):
        if self.forecast is None:
            return None
        return self.base_date + timedelta(days=self.forecast)


def build_forecast(base_date, intervals):
    forecast = Forecast(intervals)
    schedule = Schedule(base_date, forecast)
    return schedule.calculate()


if __name__ == "__main__":
    base = datetime(2024, 1, 1)
    data = [3, 4, 5, 6]
    result = build_forecast(base, data)
    print(result)
