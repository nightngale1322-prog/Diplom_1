import pytest
import pytest_cov
from unittest.mock import Mock, patch
from praktikum.bun import Bun
import allure
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from praktikum.database import Database


class TestDatabase:
    @allure.title('Проверка возврата количества булочек из database')
    @allure.step('Создаем экземпляр database и проверяем длину списка, возвращаемого методом available_buns')
    def test_available_buns_returns_buns_count(self):
        database = Database()
        buns = database.available_buns() 
        assert len(buns) == 3    

    @allure.title('Проверка возврата количества ингредиентов из database')
    @allure.step('Создаем экземпляр database и проверяем длину списка, возвращаемого методом available_ingredients')
    def test_available_ingredients_returns_ingredients_count(self):
        database = Database()
        ingredients = database.available_ingredients() 
        assert len(ingredients) == 6

    @allure.title('Проверка возврата третьего элемента из database для ингредиентов')
    @allure.step('Мокаем ответ от database для сравнения и проверяем третий возвращаемый элемент')
    @patch('praktikum.database.Ingredient')
    def test_available_ingredients_returns_correct_list_item(self, mock_ingredient_class):
        
        mock_sauce1 = Mock()
        mock_sauce1.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_sauce1.get_name.return_value = "hot sauce"
        mock_sauce1.get_price.return_value = 100

        mock_sauce2 = Mock()
        mock_sauce2.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_sauce2.get_name.return_value = "sour cream"
        mock_sauce2.get_price.return_value = 200

        mock_sauce3 = Mock()
        mock_sauce3.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_sauce3.get_name.return_value = "chili sauce"
        mock_sauce3.get_price.return_value = 300

        mock_filling1 = Mock()
        mock_filling1.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_filling1.get_name.return_value = "cutlet"
        mock_filling1.get_price.return_value = 100

        mock_filling2 = Mock()
        mock_filling2.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_filling2.get_name.return_value = "dinosaur"
        mock_filling2.get_price.return_value = 200

        mock_filling3 = Mock()
        mock_filling3.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_filling3.get_name.return_value = "sausage"
        mock_filling3.get_price.return_value = 300

        mock_ingredient_class.side_effect = iter([
            mock_sauce1,
            mock_sauce2,
            mock_sauce3,
            mock_filling1,
            mock_filling2,
            mock_filling3
        ])

        database = Database()

        result = database.available_ingredients()
        assert result[2] == mock_sauce3

    @allure.title('Проверка возврата первого элемента из database для булочек')
    @allure.step('Мокаем ответ от database для сравнения и проверяем второй возвращаемый элемент')
    @patch('praktikum.database.Bun')
    def test_available_bun_returns_correct_list_item(self, mock_buns_class):
        
        mock_bun1 = Mock()
        mock_bun1.get_name.return_value = "black bun"
        mock_bun1.get_price.return_value = 100

        mock_bun2 = Mock()
        mock_bun2.get_name.return_value = "white bun"
        mock_bun2.get_price.return_value = 200

        mock_bun3 = Mock()
        mock_bun3.get_name.return_value = "red bun"
        mock_bun3.get_price.return_value = 300

        mock_buns_class.side_effect = iter([
            mock_bun1, mock_bun2, mock_bun3
        ])

        database = Database()

        result = database.available_buns()
        assert result[1] == mock_bun2
