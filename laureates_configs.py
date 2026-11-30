
from json_dict_processing import create_processor
from prizes_configs import prize_processor


def process_year(year_string):
    """
    Извлекает год из YYYY-MM-DD формата даты.
    """
    if not isinstance(year_string, str) or len(year_string) < 4:
        return None

    return int(year_string[:4])


PERSON_CONFIG = {
    'id': (
        ['id'],
        int
    ),

    'name': ['knownName', 'en'],

    'gender': ['gender'],

    'birth_year': (
        ['birth', 'date'],
        process_year
    ),

    'country_birth': [
        'birth', 'place', 'country', 'en'
    ],

    'country_now': [
        'birth', 'place', 'countryNow', 'en'
    ],

    'prizes_relevant': (
        ['nobelPrizes'],
        prize_processor()
    )
}


ORG_CONFIG = {
    'id': (
        ['id'],
        int
    ),

    'name': ['orgName', 'en'],

    'founded_year': (
        ['founded', 'date'],
        process_year
    ),

    'country_founded': [
        'founded', 'place', 'country', 'en'
    ],

    'country_now': [
        'founded', 'place', 'countryNow', 'en'
    ],

    'prizes_relevant': (
        ['nobelPrizes'],
        prize_processor()
    )
}


def person_processor():
    """
    Создает процессор из PERSON_CONFIG
    """
    return create_processor(
        PERSON_CONFIG,
        list_processor=False
    )


def org_processor():
    """
    Создает процессор из ORG_CONFIG
    """
    return create_processor(
        ORG_CONFIG,
        list_processor=False
    )
