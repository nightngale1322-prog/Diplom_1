import pytest
import pytest_cov
from praktikum.bun import Bun
import allure
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING




class TestBurger:
    @allure.title('Проверка возврата заданного бургера')
    @allure.step('Задаем наименование и цену бургеру и проверяем возврат заданного бургера')
    def test_set_bun_returns_bun(self):
        test_burger = Burger()
        burger = Bun('Селедка с шубой', 459.99)
        test_burger.set_buns(burger)
        assert test_burger.bun == burger

    @allure.title('Проверка возврата количества заданного ингредиента бургера')
    @allure.step('Задаем ингредиент, его наименование и цену и проверяем, что ингредиент добавился в список один раз')
    def test_add_ingredient_one_time_success(self):
        burger = Burger()
        ingredients = Ingredient(INGREDIENT_TYPE_SAUCE, '1000 островов', 100.0)
        burger.add_ingredient (ingredients)
        assert len(burger.ingredients) == 1

    @allure.title('Проверка возврата заданного ингредиента бургера')
    @allure.step('Задаем ингредиент, его наименование и цену и проверяем, что ингредиент добавился в список')
    @pytest.mark.parametrize("ingredient_type, ingredient_name, price", [
    (INGREDIENT_TYPE_SAUCE, "Сырный", 50.0),
    (INGREDIENT_TYPE_FILLING, "Тофу", 150.0)
])
    def test_add_ingredient_success(self,ingredient_type, ingredient_name, price):
        burger = Burger()
        ingredients = Ingredient(ingredient_type, ingredient_name, price)
        burger.add_ingredient (ingredients)
        assert ingredients in burger.ingredients

    @allure.title('Проверка удаления ингредиента бургера по индексу')
    @allure.step('Задаем ингредиент, его наименование и цену и проверяем, что ингредиент удаляется из списка')
    def test_remove_ingredient_success(self):
        burger = Burger()
        ingredients = Ingredient(INGREDIENT_TYPE_FILLING, 'Тофу', 150.0)
        burger.add_ingredient (ingredients)
        burger.remove_ingredient(0)
        assert ingredients not in burger.ingredients
        
    @allure.title('Проверка перестановки ингредиентов местами')
    @allure.step('Задаем ингредиенты, их наименование и цену и проверяем, что метод переставляет их местами')
    def test_move_ingredient_success(self):
        burger = Burger()
        ingredients_1 = Ingredient(INGREDIENT_TYPE_FILLING, 'Тофу', 150.0)
        ingredients_2 = Ingredient(INGREDIENT_TYPE_SAUCE, '1000 островов', 100.0)
        burger.add_ingredient (ingredients_1)
        burger.add_ingredient(ingredients_2)
        burger.move_ingredient(0,1)
        position = burger.ingredients.index (ingredients_1)
        assert position == 1

    @allure.title('Проверка возврата стоимости бургера с дополнительными ингредиентами')
    @allure.step('Добавляем ингредиенты и проверяем, что цена меняется')
    @pytest.mark.parametrize("ingredient_type, ingredient_name, price, expected_total", [
    (INGREDIENT_TYPE_SAUCE, "Сырный", 50.0, 650.0),
    (INGREDIENT_TYPE_FILLING, "Тофу", 150.0, 750.0)
])
    def test_get_price_with_ingredients_correct_price(self,ingredient_type, ingredient_name, price, expected_total):
        test_burger = Burger()
        burger = Bun('Бургерок', 300.0)
        test_burger.set_buns(burger)
        ingredients = Ingredient(ingredient_type, ingredient_name, price)
        test_burger.add_ingredient(ingredients)
        assert test_burger.get_price() == expected_total

    @allure.title('Проверка возврата стоимости бургера без дополнительных ингредиентов')
    @allure.step('Создаем бургер без дополнительных ингредиентов и проверяем, что цена считается правильно')
    def test_get_price_without_ingredients_correct_price(self):
        test_burger = Burger()
        burger = Bun('Бутер', 150.0)
        test_burger.set_buns(burger)
        assert test_burger.get_price() == 300.0

    @allure.title('Проверка возврата заполненного чека')
    @allure.step('Создаем бургер, делаем чек и проверяем, что информация выводится корректно')
    def test_get_receipt(self):
        burger = Burger()
        bun = Bun('Классическая', 200.0)
        burger.set_buns(bun)

        ingredient1 = Ingredient(INGREDIENT_TYPE_FILLING, 'Помидор', 50.0)
        ingredient2 = Ingredient(INGREDIENT_TYPE_SAUCE, 'Сыр', 80.0)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)

        expected_price = 530.0
        expected_receipt = (
        '(==== Классическая ====)\n'
        '= filling Помидор =\n'
        '= sauce Сыр =\n'
        '(==== Классическая ====)\n\n'
        f'Price: {expected_price}'
    )
        receipt = burger.get_receipt()
        
        assert receipt == expected_receipt
        

    @allure.title('Проверка возврата чека с пустым бургером')
    @allure.step('Создаем бургер, делаем чек и проверяем, что выводится информация о пустом бургере')
    def test_empty_burger_receipt(self):
        burger = Burger()
        bun = Bun(None, 0.0)
        burger.set_buns(bun)
        receipt = burger.get_receipt()
        assert '(==== None ====)' in receipt  
        assert 'Price: 0.0' in receipt       