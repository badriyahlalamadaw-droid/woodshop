# === Stage 19: Топ записей ===
# Project: WoodShop
from collections import Counter


class WoodShop:
    """Рабочая зона для расчётов по изделиям мастерской."""

    def __init__(self):
        self.items = []

    def add_item(self, name, species, volume, status):
        """Добавляет изделие в список."""
        self.items.append(
            {"name": name, "species": species, "volume": volume, "status": status}
        )

    def top_by_volume(self, n):
        """Возвращает топ-N изделий по убыванию объёма."""
        return sorted(self.items, key=lambda item: item["volume"], reverse=True)[:n]

    def top_by_name(self, n):
        """Возвращает топ-N изделий по алфавиту."""
        return sorted(self.items, key=lambda item: item["name"])[:n]

    def top_by_status(self, n, status):
        """Возвращает топ-N изделий с заданным статусом по объёму."""
        filtered = [item for item in self.items if item["status"] == status]
        return sorted(filtered, key=lambda item: item["volume"], reverse=True)[:n]

    def top_species(self, n):
        """Возвращает топ-N пород по количеству изделий."""
        species_counter = Counter(item["species"] for item in self.items)
        top_species = species_counter.most_common(n)
        return [
            {"species": species, "count": count}
            for species, count in sorted(top_species, key=lambda x: x[1], reverse=True)
        ]

    def top_by_volume_filtered(self, n, status=None, species=None):
        """Возвращает топ-N изделий с фильтрацией по статусу и породе."""
        filtered = self.items
        if status:
            filtered = [item for item in filtered if item["status"] == status]
        if species:
            filtered = [item for item in filtered if item["species"] == species]
        return sorted(filtered, key=lambda item: item["volume"], reverse=True)[:n]
