#wyświetla produkty, formularz i obsługuje kliknięcia użytkownika
#dane narazie w pamięci

import flet as ft
from fridge_manager.domain.fridge import Fridge
from fridge_manager.domain.food import FoodItem

class FridgeView(ft.Column):
    #dziedziczenie po column pozwala na dostęp do controls, spacing, aligment, update()
    def __init__(self, fridge: Fridge, foods: dict[str, FoodItem]):
        super().__init__()

        self.fridge = fridge
        self.foods = foods
        self.product_list = ft.Column() #pusty kontener graficzny
        self.controls = [
            ft.Text("Moja lodówka"),
            self.product_list]

        self.refresh()


    def refresh(self):
        self.product_list.controls.clear() #czyści zawartość poprzedniej listy product_list

        for food in self.foods.values():
            amount = self.fridge.available(food)

            if amount > 0:
                self.product_list.controls.append(
                    ft.Text(
                        f"{food.name}: {amount:g} {food.stock_unit.name}"
                    )
                )
        if self.page is not None:
            self.update()

    def add_product(self, food_name: str, amount: float):
        food = self.foods[food_name.casefold()]

        self.fridge.add(food,amount,food.stock_unit)
        #TODO dodać możliwość dodawania produktu dla użytkonika / interfejs
        self.refresh()