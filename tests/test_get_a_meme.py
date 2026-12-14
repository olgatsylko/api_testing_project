import allure
import pytest

from schemas.meme_schemas import MEME_SCHEMA


@allure.feature('Get a Meme')
@allure.story('Meme is got successfully')
@allure.title('Validate that existing meme can be got successfully')
def test_get_a_meme(get_meme_endpoint, new_meme_id, token):
    get_meme_endpoint.get_meme(new_meme_id, token)
    get_meme_endpoint.check_status(200)
    get_meme_endpoint.check_field('id', new_meme_id)
    get_meme_endpoint.check_schema(MEME_SCHEMA)


@pytest.mark.negative
@allure.feature('Get a Meme')
@allure.story('Meme is not got without token')
@allure.title('Negative test: Check that meme is not got without token')
def test_get_a_meme_without_token(get_meme_endpoint, new_meme_id):
    get_meme_endpoint.get_meme(new_meme_id)
    get_meme_endpoint.check_status(401)


@pytest.mark.negative
@allure.feature('Get a Meme')
@allure.story('Meme is not got with invalid token')
@allure.title('Negative test: Check that meme is not got with invalid token')
def test_get_a_meme_with_invalid_token(get_meme_endpoint, new_meme_id):
    get_meme_endpoint.get_meme(new_meme_id, 'invalid_token')
    get_meme_endpoint.check_status(401)


@pytest.mark.negative
@allure.feature('Get a Meme')
@allure.story('Meme is not got with invalid id')
@allure.title('Negative test: Check that meme is not got with invalid id')
def test_get_a_meme_with_invalid_id(get_meme_endpoint, token):
    get_meme_endpoint.get_meme('invalid_id', token)
    get_meme_endpoint.check_status(404)
