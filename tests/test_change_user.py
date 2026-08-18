import allure
from api_methods import ApiUser
from helpers import Helpers
from data import Credential, Message


class TestChangeUser:
    @allure.title('Изменение данных пользователя с авторизацией')
    def test_change_user_with_auth(self):
        # Создаём пользователя
        email = Helpers.generate_random_email(10)
        password = Helpers.generate_random_string(10)
        name = Helpers.generate_random_string(10)
        response = ApiUser.create_user(email, password, name)
        access_token = response.json()['accessToken']

        # Изменяем данные пользователя
        email = Helpers.generate_random_email(10)
        name = Helpers.generate_random_string(10)
        ApiUser.change_user(access_token, email, password, name)

        # Проверяем что данные изменились
        response = ApiUser.get_user(access_token)
        assert response.json()['user']['email'] == email
        assert response.json()['user']['name'] == name

    @allure.title('Изменение данных пользователя без авторизации')
    def test_change_user_without_auth(self):
        # Создаём пользователя
        email = Credential.email
        password = Credential.password
        name = Credential.name

        # Изменяем данные пользователя
        response = ApiUser.change_user('', email, password, name)
        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == Message.not_authorize

