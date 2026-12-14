import requests
import allure

from endpoints.base_endpoint import BaseEndpoint

class UpdateMeme(BaseEndpoint):
    @allure.step('Update a meme')
    def update_meme(self, payload, meme_id, token=None):
        self.response = requests.put(
            f'{self.url}/meme/{meme_id}',
            json=payload,
            headers=self.make_headers(token)
        )
        self._parse_json()