import allure
from api_methods import ApiUser, ApiOrder
from data import Credential, Message


class TestGetOrder:
    @allure.title('Получение заказов авторизованного пользователя')
    def test_get_order_auth_user(self):
        email = Credential.email
        password = Credential.password
        name = Credential.name
        response = ApiUser.login_user(email, password, name)
        access_token = response.json()['accessToken']

        # Получаем список заказов
        response = ApiOrder.get_orders(access_token)
        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Получение заказов неавторизованного пользователя')
    def test_get_order_auth_user(self):
        # Получаем список заказов
        response = ApiOrder.get_orders('')
        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == Message.not_authorize
