AUTHORIZE_SCHEMA = {
    'type': 'object',
    'required': ['token', 'user'],
    'additionalProperties': False,
    'properties': {
        'token': {'type': 'string', 'minLength': 1},
        'user': {'type': 'string'},
    },
}

MEME_SCHEMA = {
    'type': 'object',
    'required': ['id', 'info', 'tags', 'text', 'updated_by', 'url'],
    'additionalProperties': False,
    'properties': {
        'id': {'type': 'integer'},
        'info': {'type': 'object', 'additionalProperties': True},
        'tags': {
            'type': 'array',
            'items': {'type': 'string'},
        },
        'text': {'type': 'string'},
        'updated_by': {'type': 'string'},
        'url': {'type': 'string'},
    },
}

ALL_MEMES_SCHEMA = {
    'type': 'object',
    'required': ['data'],
    'additionalProperties': False,
    'properties': {
        'data': {
            'type': 'array',
            'minItems': 1,
            'items': MEME_SCHEMA,
        },
    },
}
