import allure
import pytest
from schemas.meme_schemas import ALL_MEMES_SCHEMA


@allure.feature('Get all Memes')
@allure.story('All memes are got successfully')
@allure.title('Validate that all memes can be got successfully')
def test_get_all_memes(get_all_meme_endpoint, token):
    get_all_meme_endpoint.get_all_memes(token)
    get_all_meme_endpoint.check_status(200)
    get_all_meme_endpoint.check_memes_list_not_empty()


@pytest.mark.negative
@allure.feature('Get all Memes')
@allure.story('Memes are not got without token')
@allure.title('Negative test: Check that memes are not got without token')
def test_get_all_memes_without_token(get_all_meme_endpoint):
    get_all_meme_endpoint.get_all_memes()
    get_all_meme_endpoint.check_status(401)


@pytest.mark.negative
@allure.feature('Get all Memes')
@allure.story('Memes are not got with invalid token')
@allure.title('Negative test: Check that memes are not got with invalid token')
def test_get_all_memes_with_invalid_token(get_all_meme_endpoint):
    get_all_meme_endpoint.get_all_memes('invalid_token')
    get_all_meme_endpoint.check_status(401)


@allure.feature('Get all Memes')
@allure.story('Validate JSONschema for Get all Memes')
@allure.title('Validate that response matches JSONschema')
@pytest.mark.xfail(reason='Shared DB contains memes updated via PUT with str id')
def test_get_all_memes_schema(get_all_meme_endpoint, token):
    get_all_meme_endpoint.get_all_memes(token)
    get_all_meme_endpoint.check_status(200)
    get_all_meme_endpoint.check_schema(ALL_MEMES_SCHEMA)
