import pytest

from endpoints.authorization import Authorization
from endpoints.create_a_meme import CreateMeme
from endpoints.delete_a_meme import DeleteMeme
from endpoints.get_a_meme import GetAMeme
from endpoints.get_all_memes import GetAllMemes
from endpoints.update_a_meme import UpdateMeme
from test_data.meme_data import DEFAULT_MEME_PAYLOAD


@pytest.fixture()
def auth():
    return Authorization()


@pytest.fixture()
def get_meme_endpoint():
    return GetAMeme()


@pytest.fixture()
def get_all_meme_endpoint():
    return GetAllMemes()


@pytest.fixture()
def create_meme_endpoint():
    return CreateMeme()


@pytest.fixture()
def update_meme_endpoint():
    return UpdateMeme()


@pytest.fixture()
def delete_meme_endpoint():
    return DeleteMeme()


@pytest.fixture(scope='session')
def token():
    auth = Authorization()
    return auth.authorize({'name': 'test_user'})


@pytest.fixture(scope='session')
def other_token():
    auth = Authorization()
    return auth.authorize({'name': 'other_test_user'})


@pytest.fixture()
def created_meme_id(create_meme_endpoint, token):
    create_meme_endpoint.new_meme_item(DEFAULT_MEME_PAYLOAD, token)
    create_meme_endpoint.check_status(200)
    return create_meme_endpoint.meme_id


@pytest.fixture()
def new_meme_id(created_meme_id, delete_meme_endpoint, token):
    yield created_meme_id
    delete_meme_endpoint.delete_meme(created_meme_id, token)


@pytest.fixture()
def delete_created_meme(create_meme_endpoint, delete_meme_endpoint, token):
    yield
    for meme_id in create_meme_endpoint.created_meme_ids:
        delete_meme_endpoint.delete_meme(meme_id, token)
