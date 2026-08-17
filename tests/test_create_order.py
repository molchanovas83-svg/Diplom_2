import allure
from api_methods import ApiUser, ApiOrder
from data import Credential


class TestCreateOrder:
    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_auth(self):
        email = Credential.email
        password = Credential.password
        name = Credential.name
        ApiUser.login_user(email, password, name)
        response = ApiOrder.create_order([
            "691577430cc94f001a65b862",
            "691577430cc94f001a65b85f",
            "691577430cc94f001a65b859"]
        )
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['name'] == 'Spicy краторный антарианский бургер'

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth(self):
        response = ApiOrder.create_order([
            "691577430cc94f001a65b862",
            "691577430cc94f001a65b85f",
            "691577430cc94f001a65b859"]
        )
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['name'] == 'Spicy краторный антарианский бургер'

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients(self):
        response = ApiOrder.create_order(["691577430cc94f001a65b862"])
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['name'] == 'Антарианский бургер'

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self):
        response = ApiOrder.create_order([])
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Ingredient ids must be provided'

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_incorrect_ingredients(self):
        response = ApiOrder.create_order(["691577431cc94f001a65b861"])
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == 'One or more ids provided are incorrect'
