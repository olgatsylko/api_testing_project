import allure
import requests

from endpoints.base_endpoint import BaseEndpoint


class CreateMeme(BaseEndpoint):
    def __init__(self):
        super().__init__()
        self.meme_id = None
        self.created_meme_ids = []

    @allure.step('Create a meme')
    def new_meme_item(self, payload, token=None):
        self.meme_id = None
        self.response = requests.post(
            f'{self.url}/meme',
            json=payload,
            headers=self.make_headers(token),
        )
        self._parse_json()

        if self.response.status_code == 200 and isinstance(self.json, dict):
            self.meme_id = self.json.get('id')
            if self.meme_id is not None:
                self.created_meme_ids.append(self.meme_id)

