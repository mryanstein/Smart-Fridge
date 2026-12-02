from .errors import InsufficientStockError
from .food import FoodItem
from .quantity import Unit


_EPSILON = 1e-9


class Fridge:
    def __init__(self) -> None:
        self._items: dict[str, float] = {}

    def add(self, food: FoodItem, amount: float, unit: Unit) -> None:
        amount_in_stock_unit = food.to_stock_unit(amount, unit)
        key = food.name.casefold()
        self._items[key] = self._items.get(key, 0.0) + amount_in_stock_unit

    def consume(self, food: FoodItem, amount: float, unit: Unit) -> None:
        amount_in_stock_unit = food.to_stock_unit(amount, unit)
        key = food.name.casefold()
        available_amount = self._items.get(key, 0.0)

        if amount_in_stock_unit > available_amount + _EPSILON:
            raise InsufficientStockError(
                f"Za mało produktu {food.name}: "
                f"potrzeba {amount_in_stock_unit:g}, "
                f"dostępne {available_amount:g}"
            )

        remaining_amount = available_amount - amount_in_stock_unit

        if remaining_amount <= _EPSILON:
            self._items.pop(key, None)
        else:
            self._items[key] = remaining_amount

    def available(self, food: FoodItem) -> float:
        return self._items.get(food.name.casefold(), 0.0)