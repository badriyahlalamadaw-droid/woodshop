# === Stage 21: Раскрой досок ===
# Project: WoodShop
from dataclasses import dataclass


@dataclass
class Board:
    name: str
    width: float
    length: float
    thickness: float

    def area(self):
        return self.width * self.length


@dataclass
class Part:
    name: str
    width: float
    length: float
    thickness: float


def _fit(width, length, available_width, available_length):
    if length > available_length or width > available_width:
        return False
    return True


def _place(partial, part, available_width, available_length):
    placed = _fit(partial.width, part.length, available_width, available_length)
    if not placed:
        placed = _fit(partial.length, part.width, available_width, available_length)
    if not placed:
        return False
    if partial.width == partial.length:
        partial.width -= part.width
        partial.length -= part.length
    else:
        partial.width -= part.length
        partial.length -= part.width
    available_width -= partial.width
    available_length -= partial.length
    return True


def cut(board, parts):
    used = []
    for part in parts:
        remaining = Board(part.width, part.length, part.thickness)
        placed = False
        for attempt in range(4):
            if remaining.area() <= 0:
                break
            if _place(remaining, part, board.width, board.length):
                used.append(part)
                placed = True
                break
            remaining = Board(board.width, board.length, part.thickness)
        if not placed:
            raise ValueError(f"Не удалось разместить деталь {part.name}")
    return used


def report(board, parts):
    used = cut(board, parts)
    total = sum(p.area() for p in parts)
    used_area = sum(p.area() for p in used)
    print(f"Доска {board.name} {board.width}x{board.length}")
    print(f"Всего деталей: {len(parts)}")
    print(f"Использовано: {len(used)}")
    print(f"Покрытие: {used_area / total * 100:.1f}%")


if __name__ == "__main__":
    board = Board("Доска", 1800.0, 300.0, 40.0)
    parts = [
        Part("Перекладина", 200.0, 1500.0, 40.0),
        Part("Перекладина", 200.0, 1500.0, 40.0),
        Part("Боковина", 250.0, 400.0, 40.0),
        Part("Боковина", 250.0, 400.0, 40.0),
        Part("Полка", 300.0, 600.0, 40.0),
    ]
    report(board, parts)
