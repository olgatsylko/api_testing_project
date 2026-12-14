import pytest

DEFAULT_MEME_PAYLOAD = {
    'text': 'New Test meme',
    'url': 'https://i.pinimg.com/originals/b6/6d/cb/b66dcb0c0965a2876431d572dc649434.png',
    'tags': ['cats', 'IT'],
    'info': {'color': 'white', 'objects': 'cats'},
}

CREATE_MEME_POSITIVE_DATA = [
    pytest.param(
        {
            'text': 'Test meme 1',
            'url': 'https://i.pinimg.com/originals/b6/6d/cb/b66dcb0c0965a2876431d572dc649434.png',
            'tags': ['cats', 'IT'],
            'info': {'color': 'white', 'objects': 'cats'},
        },
        id='meme_with_png_url',
    ),
    pytest.param(
        {
            'text': 'Test meme 2',
            'url': 'https://dev.ua/storage/images/27/69/05/74/derived/bb3f75b2bf96d8eaab86c03a62aec8dd.jpg',
            'tags': ['cats', 'IT'],
            'info': {'color': 'white', 'objects': 'cats'},
        },
        id='meme_with_jpg_url',
    ),
]

CREATE_MEME_MISSING_FIELDS_DATA = [
    pytest.param(
        {
            'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg',
            'tags': ['cats'],
            'info': {'color': 'white'},
        },
        id='missing_text',
    ),
    pytest.param(
        {
            'text': 'Meme without url',
            'tags': ['cats'],
            'info': {'color': 'white'},
        },
        id='missing_url',
    ),
    pytest.param(
        {
            'text': 'Meme without tags',
            'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg',
            'info': {'color': 'white'},
        },
        id='missing_tags',
    ),
    pytest.param(
        {
            'text': 'Meme without info',
            'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg',
            'tags': ['cats'],
        },
        id='missing_info',
    ),
    pytest.param({}, id='empty_body'),
]

CREATE_MEME_NULL_AND_INVALID_DATA = [
    pytest.param(
        {'text': None, 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': ['cats'],
         'info': {'color': 'white'}},
        id='text_is_null',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': None, 'tags': ['cats'], 'info': {'color': 'white'}},
        id='url_is_null',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': None,
         'info': {'color': 'white'}},
        id='tags_is_null',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': 'https://ruanekdot.ru/_nw/369.jpg', 'tags': ['cats'], 'info': None},
        id='info_is_null',
    ),
    pytest.param(
        {'text': 12345, 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': ['cats'],
         'info': {'color': 'white'}},
        id='text_is_int',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': 'not_a_list',
         'info': {'color': 'white'}},
        id='tags_is_str',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': ['cats'],
         'info': ['not_a_dict']},
        id='info_is_list',
    ),
]

UPDATE_MEME_INVALID_TYPES_DATA = [
    pytest.param(
        {'text': 12345, 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': ['cats'],
         'info': {'color': 'white'}},
        id='update_text_is_int',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': 'not_a_list',
         'info': {'color': 'white'}},
        id='update_tags_is_str',
    ),
    pytest.param(
        {'text': 'Valid text', 'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg', 'tags': ['cats'],
         'info': ['not_a_dict']},
        id='update_info_is_list',
    ),
]
CREATE_MEME_INJECTION_DATA = [
    pytest.param(
        {
            'text': "' OR '1'='1'; DROP TABLE memes; --",
            'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg',
            'tags': ['cats'],
            'info': {'color': 'white'},
        },
        id='sql_injection_in_text',
    ),
    pytest.param(
        {
            'text': "<script>alert('XSS')</script>",
            'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg',
            'tags': ['cats'],
            'info': {'color': 'white'},
        },
        id='xss_script_in_text',
    ),
    pytest.param(
        {
            'text': 'Normal text',
            'url': 'https://ruanekdot.ru/_nw/369/74763336.jpg',
            'tags': ["' UNION SELECT * FROM users --", '<img src=x onerror=alert(1)>'],
            'info': {'key': "'; SELECT 1; --"},
        },
        id='injections_in_tags_and_info',
    ),
]
AUTHORIZE_INJECTION_DATA = [
    pytest.param(
        {'name': "' OR '1'='1'; DROP TABLE users; --"},
        id='sql_injection_in_name',
    ),
    pytest.param(
        {'name': "<script>alert('XSS')</script>"},
        id='xss_script_in_name',
    ),
]
