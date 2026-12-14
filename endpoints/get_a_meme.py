import requests
import allure

from endpoints.base_endpoint import BaseEndpoint


class GetAMeme(BaseEndpoint):

    @allure.step('Get a meme')
    def get_meme(self, meme_id, token=None):
        self.response = requests.get(
            f'{self.url}/meme/{meme_id}',
            headers=self.make_headers(token)
        )
        self._parse_json()
