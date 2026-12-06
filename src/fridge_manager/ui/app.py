import flet as ft
from fridge_manager.domain.food import VolumeItem, WeightItem, PieceItem
from fridge_manager.domain.quantity import Unit


def main(page: ft.Page) -> None:
    #dodawanie fordutów do słownika foods
    foods = {               #foods: dict[str, FoodItem]
        "mleko": VolumeItem("Mleko", Unit.L, 1),
        "makaron": WeightItem("Makaron", Unit.KG),
        "jajka": PieceItem("Jajka", Unit.PCS, 60)
    }

