import allure
import requests
from jsonschema import validate


class BaseEndpoint:
    url = 'http://memesapi.course.qa-practice.com'

    def __init__(self):
        self.response = None
        self.json = None

    def make_headers(self, token=None):
        headers = {'Content-Type': 'application/json'}
        if token:
            headers['Authorization'] = token
        return headers

    def _parse_json(self):
        try:
            self.json = self.response.json()
        except requests.exceptions.JSONDecodeError:
            self.json = None

    @allure.step('Check the response status code is expected')
    def check_status(self, expected_code):
        assert self.response.status_code == expected_code, (
            f'Expected {expected_code}, got {self.response.status_code}: {self.response.text}'
        )

    @allure.step('Check a value in the field')
    def check_field(self, field, value):
        assert self.json[field] == value, (
            f'Field "{field}": expected {value!r}, got {self.json[field]!r}'
        )

    @allure.step('Check that object id is correct')
    def check_response_data_id_correct(self):
        assert isinstance(self.json['id'], int), 'Id is not an integer'

    @allure.step('Validate response JSON schema')
    def check_schema(self, schema):
        validate(instance=self.json, schema=schema)
