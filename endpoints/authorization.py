import requests
import allure

from endpoints.base_endpoint import BaseEndpoint


class Authorization(BaseEndpoint):

    def __init__(self):
        super().__init__()
        self.token = None
        self.user = None

    @allure.step('Authorize user')
    def authorize(self, payload):
        self.response = requests.post(
            f'{self.url}/authorize',
            json=payload,
            headers=self.make_headers()
        )
        self._parse_json()

        if self.response.ok:
            self.token = self.json['token']
            self.user = self.json['user']

        return self.token

    @allure.step('Check token status')
    def check_token(self, token):
        self.response = requests.get(
            f'{self.url}/authorize/{token}',
            headers=self.make_headers(),
        )
        self._parse_json()
