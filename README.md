# Smart-Fridge (FridgeManager)

Smart-Fridge to niewielka aplikacja desktopowa do ewidencji produktów w lodówce. Jest napisana w Pythonie, a jej interfejs graficzny wykorzystuje Flet.

## Co działa obecnie

- Wyświetlanie produktów znajdujących się w lodówce.
- Dodawanie dodatniej ilości produktu z wbudowanego katalogu.
- Przeliczanie zgodnych jednostek: gramy i kilogramy oraz mililitry i litry.
- Obsługa produktów na wagę, na objętość i na sztuki.
- Logika domenowa pozwala zużywać zapasy i zgłasza błąd, gdy próbujemy pobrać więcej produktu, niż jest dostępne.

Katalog zawiera obecnie mleko, makaron, jajka, mąkę i wodę. Przy uruchomieniu aplikacja pokazuje przykładowy zapas: 2 litry mleka i 6 jajek.

**Ograniczenia obecnej wersji:** katalog produktów jest zapisany w kodzie, interfejs nie udostępnia jeszcze zużywania produktów, a stan lodówki istnieje tylko w pamięci. Zmiany znikają po zamknięciu aplikacji. Przepisy, listy zakupów, liczenie kalorii i zapis danych na dysku nie są jeszcze zaimplementowane.

## Uruchomienie wydanej aplikacji

Paczka jest przeznaczona dla **Windows 10/11 (x64)**. Do uruchomienia gotowego programu nie potrzeba Pythona.

1. Pobierz `FridgeManager-vX.Y.Z-windows.zip` z [GitHub Releases](https://github.com/mryanstein/Smart-Fridge/releases).
2. Rozpakuj archiwum.
3. Uruchom `FridgeManager.exe`.

Windows może wyświetlić ostrzeżenie SmartScreen, ponieważ aplikacja nie jest podpisana certyfikatem.

## Środowisko deweloperskie

Projekt wymaga Pythona **3.14 lub nowszego**. Wersja używana w projekcie jest wskazana w `.python-version`. Menedżer [uv](https://docs.astral.sh/uv/) może ją zainstalować i zarządza środowiskiem oraz zależnościami.

Po zainstalowaniu uv i pobraniu repozytorium uruchom:

```powershell
uv sync --locked
```

Uruchom aplikację:

```powershell
uv run python -m fridge_manager
```

Uruchom testy:

```powershell
uv run pytest
```

Lokalne zbudowanie pliku wykonywalnego jest dostępne na Windows:

```powershell
uv run flet pack src/fridge_manager/__main__.py --name FridgeManager --yes
```

Plik wynikowy powstaje w `dist/FridgeManager.exe`. PyInstaller jest zależnością deweloperską i instaluje się przez `uv sync`.

## Architektura

Warstwa domenowa obsługuje jednostki, rodzaje produktów i stan lodówki. Interfejs Flet korzysta z niej, aby wyświetlać zapasy i dodawać produkty.

```mermaid
classDiagram
    class Kind {
        <<enumeration>>
        MASS
        VOLUME
        COUNT
    }

    class Unit {
        <<enumeration>>
        G
        KG
        ML
        L
        PCS
        +convert(amount, target)
    }

    class FoodItem {
        <<abstract>>
        -name
        -stock_unit
        +to_stock_unit(amount, unit)
        +to_grams(amount, unit)
    }

    class WeightItem
    class VolumeItem
    class PieceItem

    class Fridge {
        -items
        +add(food, amount, unit)
        +consume(food, amount, unit)
        +available(food)
    }

    class FridgeView {
        +refresh_products()
        +add_product(food_name, amount)
    }

    Unit --> Kind
    FoodItem <|-- WeightItem
    FoodItem <|-- VolumeItem
    FoodItem <|-- PieceItem
    Fridge ..> FoodItem : używa
    FridgeView ..> Fridge : wyświetla i zmienia stan
    FridgeView ..> FoodItem : korzysta z katalogu
```

### Zastosowane koncepcje obiektowe

| Koncepcja | Zastosowanie | Uzasadnienie |
| :--- | :--- | :--- |
| Hermetyzacja | `FoodItem._name`, `FoodItem._stock_unit`, `Fridge._items` | Stan wewnętrzny jest zmieniany przez metody domenowe, a nie bezpośrednio przez interfejs. |
| Abstrakcja | Abstrakcyjna klasa `FoodItem` w `src/fridge_manager/domain/food.py` | Definiuje wspólny interfejs dla produktów o różnych jednostkach i sposobach przeliczania. |
| Dziedziczenie | `WeightItem`, `VolumeItem` i `PieceItem` dziedziczą po `FoodItem` | Każdy rodzaj produktu definiuje właściwe dla siebie przeliczanie na gramy. |
| Polimorfizm | Różne implementacje `to_grams()` w typach produktów | Kod może korzystać ze wspólnego typu `FoodItem` bez rozpoznawania konkretnego podtypu. |
| Obsługa błędów | `DomainError` i klasy pochodne w `src/fridge_manager/domain/errors.py` | Błędne jednostki, ilości i nazwy oraz brak zapasu są sygnalizowane jawnie. |

## Testy i automatyzacja

Testy jednostkowe znajdują się w `tests/`. Uruchomisz je poleceniem `uv run pytest`. Obejmują przeliczanie jednostek, rodzaje produktów, stan lodówki i punkt wejścia aplikacji.

Workflow GitHub Actions znajdują się w `.github/workflows/`:

- `test.yml` uruchamia testy po pushu do `main` oraz dla pull requestów kierowanych do `main`.
- `release.yml` uruchamia się dla tagów wersji, np. `v0.1.0`. Sprawdza zgodność tagu z wersją w `pyproject.toml`, uruchamia testy, buduje aplikację Windows, tworzy ZIP z `.exe` i tym README, a następnie publikuje GitHub Release.

Aby przygotować wydanie, zaktualizuj wersję w `pyproject.toml`, scal zmianę do `main` i wypchnij zgodny tag `vX.Y.Z`. Paczka zostanie opublikowana w GitHub Releases. Wgranie jej na UPeL jest osobnym, ręcznym krokiem.

## Struktura projektu

```text
src/fridge_manager/
├── __main__.py             # punkt wejścia aplikacji
├── domain/
│   ├── errors.py            # wyjątki domenowe
│   ├── food.py              # abstrakcyjny i konkretne typy produktów
│   ├── fridge.py            # operacje na zapasach
│   └── quantity.py          # jednostki i przeliczanie
└── ui/
    ├── app.py               # strona Flet i katalog produktów
    └── fridge_view.py       # widok lodówki
tests/                       # testy pytest
```

## Rejestr użycia LLM

| Plik lub obszar | Narzędzie | Zastosowanie i weryfikacja |
| :--- | :--- | :--- |
| `.github/workflows/release.yml`, `.github/workflows/test.yml`, `pyproject.toml`, `uv.lock` | Copilot | Pomoc przy workflow CI/wydania i zależnościach do budowania; zweryfikowano przez `uv sync --locked`, testy oraz lokalny build Windows. |
| `README.md`, `.gitignore` | Copilot | Pomoc przy opracowaniu dokumentacji na podstawie kodu i reguły ignorowania; opis porównano z implementacją, a regułę sprawdzono lokalnie. |

## Autorzy

- Jan Habdas ([mryanstein](https://github.com/mryanstein))
- Małgorzata Hycnar ([mhycnar](https://github.com/mhycnar))
