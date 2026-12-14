import allure
import pytest
from schemas.meme_schemas import AUTHORIZE_SCHEMA
from test_data.meme_data import AUTHORIZE_INJECTION_DATA


@allure.feature('Authorization')
@allure.story('Status code 200 for valid token')
@allure.title('Check status code for valid token')
def test_token_is_alive(auth, token):
    auth.check_token(token)
    auth.check_status(200)


@allure.feature('Authorization')
@allure.story('Authorize with valid name')
@allure.title('Check user for valid token')
def test_authorize_valid(auth):
    auth.authorize({'name': 'helga'})
    auth.check_status(200)
    auth.check_schema(AUTHORIZE_SCHEMA)
    auth.check_field('user', 'helga')


@allure.feature('Authorization')
@allure.story('Security: handling SQLi and XSS payloads')
@allure.title('Check that server handles injection strings in name safely')
@pytest.mark.parametrize('payload', AUTHORIZE_INJECTION_DATA)
def test_authorize_with_injections(auth, payload):
    auth.authorize(payload)
    auth.check_status(200)
    auth.check_field('user', payload['name'])


@pytest.mark.negative
@allure.feature('Authorization')
@allure.story('Status code for invalid token')
@allure.title('Negative test: Check status code for invalid token')
def test_token_is_invalid(auth):
    auth.check_token('invalid_token')
    auth.check_status(404)


@pytest.mark.negative
@allure.feature('Authorization')
@allure.story('Authorize without name')
@allure.title('Negative test: Check authorization fails without name')
def test_authorize_without_name(auth):
    auth.authorize({})
    auth.check_status(400)


@pytest.mark.negative
@allure.feature('Authorization')
@allure.story('Authorize with invalid name')
@allure.title('Negative test: Check authorization fails with invalid name')
def test_authorize_with_invalid_name(auth):
    auth.authorize({'name': 123})
    auth.check_status(400)
