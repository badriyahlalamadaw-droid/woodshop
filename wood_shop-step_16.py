# === Stage 16: Общая сводка ===
# Project: WoodShop
from datetime import datetime


class WoodShopSummary:
    """Формирует сводку по всем изделиям: общее количество,
    распределение по породам и самые свежие записи."""

    def __init__(self, products):
        self.products = list(products)

    def count(self):
        return len(self.products)

    def distribution_by_species(self):
        counts = {}
        for product in self.products:
            species = product.species
            counts[species] = counts.get(species, 0) + 1
        return counts

    def fresh_records(self, limit=3):
        if not self.products:
            return []
        return sorted(
            self.products,
            key=lambda p: p.updated_at,
            reverse=True,
        )[:limit]

    def summary(self):
        species = self.distribution_by_species()
        sorted_species = sorted(
            species.items(),
            key=lambda item: item[1],
            reverse=True,
        )
        lines = [
            f"Всего изделий: {self.count()}",
            "Распределение по породам:",
        ]
        for name, total in sorted_species:
            lines.append(f"  {name}: {total}")
        lines.append("Самые свежие записи:")
        for product in self.fresh_records():
            lines.append(
                f"  {product.name} ({product.species}) "
                f"- {product.volume} м³, {product.updated_at}"
            )
        return "\n".join(lines)


if __name__ == "__main__":
    demo = WoodShopSummary(
        [
            (
                "Стул",
                "Дуб",
                1.2,
                "в работе",
                datetime(2024, 5, 10),
            ),
            (
                "Стол",
                "Ясень",
                3.5,
                "готов",
                datetime(2024, 5, 11),
            ),
            (
                "Стул",
                "Ясень",
                0.8,
                "готов",
                datetime(2024, 5, 12),
            ),
        ],
    )
    print(demo.summary())
