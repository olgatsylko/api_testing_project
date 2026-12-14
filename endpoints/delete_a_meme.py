import allure
import requests

from endpoints.base_endpoint import BaseEndpoint


class DeleteMeme(BaseEndpoint):
    @allure.step('Delete a meme')
    def delete_meme(self, meme_id, token=None):
        self.response = requests.delete(
            f'{self.url}/meme/{meme_id}',
            headers=self.make_headers(token)
        )

    @allure.step('Validate the message after deletion a meme')
    def check_message_after_deletion(self, meme_id):
        assert self.response.text == f'Meme with id {meme_id} successfully deleted', 'Message is incorrect'
