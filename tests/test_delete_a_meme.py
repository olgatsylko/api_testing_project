import allure
import pytest


@allure.feature('Delete a Meme')
@allure.story('Successfully deleted a meme')
@allure.title('Check that meme is deleted correctly')
def test_delete_a_meme(delete_meme_endpoint, get_meme_endpoint, created_meme_id, token):
    delete_meme_endpoint.delete_meme(created_meme_id, token)
    delete_meme_endpoint.check_status(200)
    delete_meme_endpoint.check_message_after_deletion(created_meme_id)
    get_meme_endpoint.get_meme(created_meme_id, token)
    get_meme_endpoint.check_status(404)


@pytest.mark.negative
@allure.feature('Delete a Meme')
@allure.story('Unauthenticated user tries to delete a meme')
@allure.title('Negative test: Check that meme is not deleted without token')
def test_delete_meme_without_token(delete_meme_endpoint, get_meme_endpoint, new_meme_id, token):
    delete_meme_endpoint.delete_meme(new_meme_id)
    delete_meme_endpoint.check_status(401)
    get_meme_endpoint.get_meme(new_meme_id, token)
    get_meme_endpoint.check_status(200)


@pytest.mark.negative
@allure.feature('Delete a Meme')
@allure.story('User tries to delete another user meme')
@allure.title('Negative test: Check that meme is not deleted by another user')
def test_delete_other_user_meme(delete_meme_endpoint, get_meme_endpoint, new_meme_id, token, other_token):
    delete_meme_endpoint.delete_meme(new_meme_id, other_token)
    delete_meme_endpoint.check_status(403)
    get_meme_endpoint.get_meme(new_meme_id, token)
    get_meme_endpoint.check_status(200)


@allure.feature('Delete a Meme')
@allure.story('Delete a non-existent meme')
@allure.title('Check that deleting a deleted meme returns 404')
def test_delete_already_deleted_meme(delete_meme_endpoint, created_meme_id, token):
    delete_meme_endpoint.delete_meme(created_meme_id, token)
    delete_meme_endpoint.check_status(200)
    delete_meme_endpoint.delete_meme(created_meme_id, token)
    delete_meme_endpoint.check_status(404)
