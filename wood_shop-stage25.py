# === Stage 25: Взвешенный рейтинг ===
# Project: WoodShop
from __future__ import annotations


class QualityScore:
    def __init__(self, weights: dict[str, float]) -> None:
        if not weights:
            raise ValueError("weights must not be empty")
        self.weights = dict(weights)

    def normalize(self) -> dict[str, float]:
        total = sum(self.weights.values())
        if total <= 0:
            raise ValueError("weights must sum to a positive value")
        return {metric: weight / total for metric, weight in self.weights.items()}

    def score(self, metrics: dict[str, float]) -> float:
        if not metrics:
            raise ValueError("metrics must not be empty")
        normalized = self.normalize()
        result = 0.0
        for metric, weight in normalized.items():
            if metric not in metrics:
                raise KeyError(f"missing metric: {metric}")
            result += metrics[metric] * weight
        return result


def rank_products(products: dict[str, dict], metrics: dict[str, dict[str, float]]) -> list[tuple[str, float]]:
    if not products:
        return []
    score = QualityScore(metrics)
    ranked = [(name, score.calculate(metrics[name])) for name, _ in products.items()]
    ranked.sort(key=lambda item: item[1], reverse=True)
    return ranked
