import allure
import pytest

from test_data.meme_data import UPDATE_MEME_INVALID_TYPES_DATA


@allure.feature('Update a Meme')
@allure.story('Successfully updated a meme')
@allure.title('Check that text meme is updated correctly')
@pytest.mark.xfail(reason='PUT /meme/{id} returns id as str instead of int')
def test_update_a_meme(update_meme_endpoint, new_meme_id, token):
    payload = {
        'id': new_meme_id,
        'text': 'Test meme - text updated',
        'url': 'https://mixnews.lv/wp-content/uploads/2024/09/13/321.webp',
        'tags': ['cats', 'IT'],
        'info': {'color': 'white', 'objects': 'cats'},
    }
    update_meme_endpoint.update_meme(payload, new_meme_id, token)
    update_meme_endpoint.check_status(200)
    update_meme_endpoint.check_field('text', payload['text'])
    update_meme_endpoint.check_field('url', payload['url'])
    update_meme_endpoint.check_field('tags', payload['tags'])
    update_meme_endpoint.check_field('info', payload['info'])
    update_meme_endpoint.check_field('id', new_meme_id)


@pytest.mark.negative
@allure.feature('Update a Meme')
@allure.story('Meme is not updated without required fields')
@allure.title('Negative test: Check that meme is not updated when only one field is sent')
def test_update_one_value_meme(update_meme_endpoint, get_meme_endpoint, new_meme_id, token):
    payload = {
        'id': new_meme_id,
        'text': 'Test meme - only text updated',
    }
    update_meme_endpoint.update_meme(payload, new_meme_id, token)
    update_meme_endpoint.check_status(400)
    get_meme_endpoint.get_meme(new_meme_id, token)
    get_meme_endpoint.check_field('text', 'New Test meme')


@pytest.mark.negative
@allure.feature('Update a Meme')
@allure.story('Unauthenticated user tries to update a meme')
@allure.title('Negative test: Check that meme is not updated without token')
def test_update_meme_without_token(update_meme_endpoint, new_meme_id):
    payload = {
        'id': new_meme_id,
        'text': 'Updated without token',
        'url': 'https://static.tildacdn.com/tild6134-3563-4630-a266-666132336134/mem-3-1024x576.jpg',
        'tags': ['cats'],
        'info': {'color': 'white'}
    }
    update_meme_endpoint.update_meme(payload, new_meme_id)
    update_meme_endpoint.check_status(401)


@pytest.mark.negative
@allure.feature('Update a Meme')
@allure.story('User tries to update another user meme')
@allure.title('Negative test: Check that meme is not updated by another user')
def test_update_other_user_meme(update_meme_endpoint, new_meme_id, other_token):
    payload = {
        'id': new_meme_id,
        'text': 'Updated by another user',
        'url': 'https://static.tildacdn.com/tild6134-3563-4630-a266-666132336134/mem-3-1024x576.jpg',
        'tags': ['cats'],
        'info': {'color': 'white'}
    }
    update_meme_endpoint.update_meme(payload, new_meme_id, other_token)
    update_meme_endpoint.check_status(403)


@pytest.mark.negative
@allure.feature('Update a Meme')
@allure.story('Mismatch between URL id and payload id')
@allure.title('Negative test: Check that meme is not updated when URL id differs from body id')
def test_update_meme_with_mismatched_id(update_meme_endpoint, new_meme_id, token):
    payload = {
        'id': 9999988,
        'text': 'Mismatched id',
        'url': 'https://static.tildacdn.com/tild6134-3563-4630-a266-666132336134/mem-3-1024x576.jpg',
        'tags': ['cats'],
        'info': {'color': 'white'}
    }
    update_meme_endpoint.update_meme(payload, new_meme_id, token)
    update_meme_endpoint.check_status(400)


@pytest.mark.negative
@allure.feature('Update a Meme')
@allure.story('Invalid field types in PUT payload')
@allure.title('Negative test: Check that meme is not updated with invalid field types')
@pytest.mark.parametrize('data', UPDATE_MEME_INVALID_TYPES_DATA)
def test_update_meme_with_invalid_types(update_meme_endpoint, new_meme_id, token, data):
    payload = {'id': new_meme_id, **data}
    update_meme_endpoint.update_meme(payload, new_meme_id, token)
    update_meme_endpoint.check_status(400)
