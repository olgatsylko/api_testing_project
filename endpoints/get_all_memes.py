import allure
import requests

from endpoints.base_endpoint import BaseEndpoint

class GetAllMemes(BaseEndpoint):
    @allure.step('Get all memes')
    def get_all_memes(self, token=None):
        self.response = requests.get(
            f'{self.url}/meme',
            headers=self.make_headers(token),
        )
        self._parse_json()

    @allure.step('Check memes list is not empty')
    def check_memes_list_not_empty(self):
        assert isinstance(self.json['data'], list), 'data is not a list'
        assert len(self.json['data']) > 0, 'Memes list is empty'
