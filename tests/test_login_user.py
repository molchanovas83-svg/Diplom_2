import allure
from api_methods import ApiUser
from helpers import Helpers
from data import Credential


class TestLoginUser:
    @allure.title('Логин под существующим пользователем')
    def test_login_user(self):
        email = Credential.email
        password = Credential.password
        name = Credential.name
        response = ApiUser.login_user(email, password, name)
        assert response.status_code == 200
        assert response.json()['user'] == {'email': email, 'name': name}

    @allure.title('Логин с неверным логином')
    def test_login_user_incorrect_login(self):
        email = Helpers.generate_random_email(10)
        password = Credential.password
        name = Credential.name
        response = ApiUser.login_user(email, password, name)
        assert response.status_code == 401
        assert response.json()['message'] == 'email or password are incorrect'

    @allure.title('Логин с неверным паролем')
    def test_login_user_incorrect_password(self):
        email = Credential.email
        password = Helpers.generate_random_string(10)
        name = Credential.name
        response = ApiUser.login_user(email, password, name)
        assert response.status_code == 401
        assert response.json()['message'] == 'email or password are incorrect'
