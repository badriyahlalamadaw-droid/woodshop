# === Stage 24: Календарная сетка ===
# Project: WoodShop
from calendar import HTMLCalendar
from datetime import date, timedelta


class BoardCell:
    def __init__(self, day_number, label, board_id=None):
        self.day_number = day_number
        self.label = label
        self.board_id = board_id


class MonthGrid:
    def __init__(self, year, month):
        self.year = year
        self.month = month
        self.days = {}

    def add_board(self, day, board_id):
        self.days[day] = board_id

    def render(self):
        lines = []
        first_day = date(self.year, self.month, 1)
        last_day = date(self.year, self.month, 1) + timedelta(days=31)
        start_weekday = first_day.weekday()
        lines.append("Month {} ({}):".format(self.month, self.year))
        for i in range(6):
            line = ""
            for j in range(7):
                index = i * 7 + j
                if index < start_weekday:
                    line += "  "
                elif index - start_weekday >= 1:
                    day = first_day + timedelta(days=index - start_weekday)
                    board = self.days.get(day)
                    if board:
                        line += "{}:{}".format(day.day, board)
                    elif day <= last_day:
                        line += "{}".format(day.day)
                    else:
                        line += "  "
                else:
                    line += "  "
            lines.append(line)
        return "\n".join(lines)
