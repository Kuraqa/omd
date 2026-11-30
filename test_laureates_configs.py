
from laureates_configs import (
    process_year,
    person_processor,
    org_processor
)


def test_process_year():
    assert process_year('1943-11-07') == 1943
    assert process_year('1922-06-19') == 1922
    assert process_year(None) is None
    assert process_year('') is None


def test_person_processor():
    person = {
        'id': '745',
        'knownName': {'en': 'A. Michael Spence'},
        'gender': 'male',
        'birth': {
            'date': '1943-11-07',
            'place': {
                'country': {'en': 'USA'},
                'countryNow': {'en': 'USA'}
            }
        },
        'nobelPrizes': [{
            'prizeAmount': 10000000,
            'prizeAmountAdjusted': 15547541,
            'awardYear': '2001',
            'category': {'en': 'Economic Sciences'},
            'prizeStatus': 'received'
        }]
    }

    processor = person_processor()
    result = processor(person)

    assert result['id'] == 745
    assert result['name'] == 'A. Michael Spence'
    assert result['gender'] == 'male'
    assert result['birth_year'] == 1943
    assert result['country_birth'] == 'USA'
    assert result['country_now'] == 'USA'
    assert result['prizes_relevant'][0]['prize_amount'] == 10000000
    assert result['prizes_relevant'][0]['award_year'] == 2001
    assert result['prizes_relevant'][0]['category_en'] == 'Economic Sciences'


def test_org_processor():
    organization = {
        'id': '999',
        'orgName': {'en': 'Example Organization'},
        'founded': {
            'date': '1948-01-01',
            'place': {
                'country': {'en': 'Switzerland'},
                'countryNow': {'en': 'Switzerland'}
            }
        },
        'nobelPrizes': []
    }

    processor = org_processor()
    result = processor(organization)

    assert result['id'] == 999
    assert result['name'] == 'Example Organization'
    assert result['founded_year'] == 1948
    assert result['country_founded'] == 'Switzerland'
    assert result['country_now'] == 'Switzerland'
    assert result['prizes_relevant'] == []


def test_person_missing_values():
    person = {'id': '123', 'knownName': {'en': 'Test Person'}}
    result = person_processor()(person)

    assert result['id'] == 123
    assert result['birth_year'] is None
    assert result['country_birth'] is None
    assert result['prizes_relevant'] is None