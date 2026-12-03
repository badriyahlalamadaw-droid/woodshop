# === Stage 14: Смена статуса ===
# Project: WoodShop
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ProductStatus(Enum):
    PLANNED = "planned"
    RAW_MATERIAL = "raw_material"
    IN_PROGRESS = "in_progress"
    FINISHED = "finished"
    SOLD = "sold"


@dataclass
class Product:
    name: str
    species: str
    volume: float
    status: ProductStatus = ProductStatus.PLANNED
    reasons: list = field(default_factory=list)

    def set_status(self, new_status: ProductStatus, reason: str) -> None:
        if new_status == self.status:
            self.reasons.append(f"{self.name}: повторный статус {new_status.value}, причина: {reason}")
            return

        allowed = {
            ProductStatus.PLANNED: (ProductStatus.RAW_MATERIAL, ProductStatus.IN_PROGRESS),
            ProductStatus.RAW_MATERIAL: (ProductStatus.IN_PROGRESS, ProductStatus.FINISHED),
            ProductStatus.IN_PROGRESS: (ProductStatus.FINISHED, ProductStatus.SOLD),
            ProductStatus.FINISHED: (ProductStatus.SOLD,),
            ProductStatus.SOLD: (),
        }

        valid_targets = allowed.get(self.status, ())
        if new_status not in valid_targets:
            valid_names = ", ".join(s.value for s in valid_targets)
            raise ValueError(
                f"Недопустимый переход для {self.name}: "
                f"{self.status.value} -> {new_status.value}. "
                f"Допустимые: {valid_names}"
            )

        self.status = new_status
        self.reasons.append(f"{self.name}: {self.status.value} -> {new_status.value}, причина: {reason}")


if __name__ == "__main__":
    item = Product("Стол", "дуб", 0.5)
    item.set_status(ProductStatus.RAW_MATERIAL, "Заготовка подготовлена")
    item.set_status(ProductStatus.IN_PROGRESS, "Раскрой выполнен")
    item.set_status(ProductStatus.FINISHED, "Отделка завершена")
    item.set_status(ProductStatus.SOLD, "Продано покупателю")
    for r in item.reasons:
        print(r)

    try:
        item.set_status(ProductStatus.PLANNED, "Ошибка")
    except ValueError as exc:
        print(exc)
