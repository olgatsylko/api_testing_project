import allure
import pytest
from schemas.meme_schemas import MEME_SCHEMA
from test_data.meme_data import (
    CREATE_MEME_MISSING_FIELDS_DATA,
    CREATE_MEME_NULL_AND_INVALID_DATA,
    CREATE_MEME_POSITIVE_DATA,
    CREATE_MEME_INJECTION_DATA
)


@allure.feature('Create a Meme')
@allure.story('Successfully created a meme')
@allure.title('Check that meme is created correctly')
@pytest.mark.parametrize('data', CREATE_MEME_POSITIVE_DATA)
def test_create_meme(create_meme_endpoint, token, data, delete_created_meme):
    create_meme_endpoint.new_meme_item(data, token)
    create_meme_endpoint.check_status(200)
    create_meme_endpoint.check_response_data_id_correct()
    create_meme_endpoint.check_field('text', data['text'])
    create_meme_endpoint.check_schema(MEME_SCHEMA)


@pytest.mark.negative
@allure.feature('Create a Meme')
@allure.story('Unauthenticated User tries to create a meme')
@allure.title('Negative test: Check that meme is not created without token')
def test_create_meme_without_token(create_meme_endpoint):
    payload = {
        'text': 'Test meme without token',
        'url': 'https://i.pinimg.com/originals/b6/6d/cb/b66dcb0c0965a2876431d572dc649434.png',
        'tags': ['cats', 'IT'],
        'info': {'color': 'grey', 'objects': 'cats'}
    }
    create_meme_endpoint.new_meme_item(payload)
    create_meme_endpoint.check_status(401)


@pytest.mark.negative
@allure.feature('Create a Meme')
@allure.story('Meme is not created without required fields')
@allure.title('Negative test: Check that meme is not created when required field is missing')
@pytest.mark.parametrize('data', CREATE_MEME_MISSING_FIELDS_DATA)
def test_create_meme_without_required_field(create_meme_endpoint, token, data, delete_created_meme):
    create_meme_endpoint.new_meme_item(data, token)
    create_meme_endpoint.check_status(400)


@pytest.mark.negative
@allure.feature('Create a Meme')
@allure.story('Meme is not created with invalid values')
@allure.title('Negative test: Check that meme is not created with invalid values')
@pytest.mark.parametrize('data', CREATE_MEME_NULL_AND_INVALID_DATA)
def test_create_meme_with_empty_or_null_values(create_meme_endpoint, token, data, delete_created_meme):
    create_meme_endpoint.new_meme_item(data, token)
    create_meme_endpoint.check_status(400)


@allure.feature('Create a Meme')
@allure.story('Security: handling SQLi and XSS payloads')
@allure.title('Check that server handles injection strings safely as plain text')
@pytest.mark.parametrize('data', CREATE_MEME_INJECTION_DATA)
def test_create_meme_with_injections(create_meme_endpoint, token, data, delete_created_meme):
    create_meme_endpoint.new_meme_item(data, token)
    create_meme_endpoint.check_status(200)
    create_meme_endpoint.check_field('text', data['text'])
    create_meme_endpoint.check_field('tags', data['tags'])
    create_meme_endpoint.check_field('info', data['info'])
