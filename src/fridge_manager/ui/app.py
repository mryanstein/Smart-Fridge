import flet as ft
from fridge_manager.domain.fridge import Fridge
from fridge_manager.domain.food import WeightItem, VolumeItem, PieceItem
from fridge_manager.domain.quantity import Unit
from fridge_manager.ui.fridge_view import FridgeView

#tworzy główną stronę aplikacji
def main(page: ft.Page):
    page.title = "SmartFridge"
    page.padding = 20 #marginesy

    foods = {#wstępnie tu sa przechowywane dostępne produkty
        "mleko": VolumeItem("Mleko", Unit.L, 1.03),
        "makaron": WeightItem("Makaron", Unit.KG),
        "jajka": PieceItem("Jajka", Unit.PCS, 60),
        "maka": WeightItem("Mąka", Unit.KG),
        "woda": VolumeItem("Woda", Unit.L, 1.0)
    }

    fridge = Fridge()

    #
    fridge.add(foods["mleko"], 2, Unit.L)
    fridge.add(foods["jajka"], 6, Unit.PCS)

    #widok aplikacji, tworzymy fridge_view zajmujący sie naszym obiektem fridge
    fridge_view = FridgeView(fridge, foods)

    #dodaje widok do strony
    page.add(fridge_view)
    fridge_view.refresh_products()


if __name__ == "__main__":
    ft.run(main)

