import pytest
import pytest_cov
import allure
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:
    @allure.title('Проверка правильности заданной цены экземпляру Ingredients')
    @allure.step('Создаем экземпляр Ingredients и проверяем возвращаемую геттером цену ингредиента')
    def test_get_price_returns_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'Сырный', 30.0)
        assert ingredient.get_price() == 30.0

    @allure.title('Проверка правильности заданного наименования экземпляру Ingredients')
    @allure.step('Создаем экземпляр Ingredients и проверяем возвращаемое геттером название ингредиента')
    def test_get_name_returns_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'Сырный', 30.0)
        assert ingredient.get_name() == 'Сырный'

    @allure.title('Проверка правильности заданного типа ингредиента экземпляру Ingredients')
    @allure.step('Создаем экземпляр Ingredients и проверяем возвращаемый геттером тип ингредиента')
    def test_get_type_returns_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'Сырный', 30.0)
        assert ingredient.get_type() == INGREDIENT_TYPE_SAUCE