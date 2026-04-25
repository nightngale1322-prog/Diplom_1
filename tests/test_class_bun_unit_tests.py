import pytest
import pytest_cov
from praktikum.bun import Bun
import allure


class TestBun:
    @allure.title('Проверка возврата заданной цены бургера')
    @allure.step('Задаем наименование и цену бургеру и проверяем возврат заданной цены')
    def test_bun_price_added_success(self):
        burger = Bun('Корабль', 409.9)
        assert burger.get_price() == 409.9

    @allure.title('Проверка возврата заданного названия бургера')
    @allure.step('Задаем наименование и цену бургеру и проверяем возврат заданного названия')
    def test_bun_name_added_success(self):
        burger = Bun('Корабль', 409.9)
        assert burger.get_name() == 'Корабль'
 

