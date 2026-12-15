#wyświetla produkty, formularz i obsługuje kliknięcia użytkownika
#dane narazie są przechowywane tylko w pamięci
#dodawania produktów tylko w jednostce ustaolonej w katalogu, narazie nie da się dodawać produktów z poza isniejącej listy

import flet as ft
import math
from fridge_manager.domain.fridge import Fridge
from fridge_manager.domain.food import FoodItem
from fridge_manager.domain.errors import DomainError

class FridgeView(ft.Column):
    #dziedziczenie po columnw flet pozwala na dostęp do controls, spacing, aligment, update()
    def __init__(self, fridge: Fridge, foods: dict[str, FoodItem]):
        super().__init__()

        self.fridge = fridge
        self.foods = foods
        self.product_list = ft.Column() #pusty kontener graficzny
        self.food_field = ft.Dropdown(
            label="Wybierz produkt",
            options=[
                ft.DropdownOption(
                    key=key,
                    text=food.name
                )
                for key, food in self.foods.items()
            ]
        )

        self.amount_field = ft.TextField(
            label="Ilość",
            keyboard_type=ft.KeyboardType.NUMBER
        )

        self.message = ft.Text("")

        # Elementy wyświetlane w widoku
        self.controls = [
            ft.Text("Moja lodówka", size=26),
            ft.Text("Produkty w lodówce"),
            self.product_list,
            ft.Divider(),
            ft.Text("Dodaj produkt", size=20),
            self.food_field,
            self.amount_field,
            ft.Button( #dodaje fizyczny przycisk i łączy go z metodą którą wykonujemy przez kliknięcie
                "Dodaj do lodówki",
                on_click=self.on_add_click
            ),
            self.message
        ]



    def refresh_products(self):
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
        food = self.foods.get(food_name.casefold())

        if food is None:
            raise ValueError("Nie znaleziono produktu")

        self.fridge.add(food,amount,food.stock_unit)
        self.refresh_products()

    def on_add_click(self, e):
        try:
            food_name = self.food_field.value

            if not food_name:
                raise ValueError("Wybierz produkt")

            amount = float(
                (self.amount_field.value or "").replace(",", ".")
            )

            if not math.isfinite(amount) or amount <= 0:
                raise ValueError("Ilość musi być dodatnia")

            self.add_product(food_name, amount)

            self.message.value = "Produkt został dodany"
            self.amount_field.value = ""

        except (ValueError, KeyError, DomainError) as error:
            self.message.value = f"Błąd: {error}"

        self.update()