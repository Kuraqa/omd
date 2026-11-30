
from json_dict_processing import (
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
    create_processor
)


def test_extract_nested_value():
    obj = {'name': {'known': {'en': 'Albert Einstein'}}}

    assert extract_nested_value(obj, ['name', 'known', 'en']) == 'Albert Einstein'
    assert extract_nested_value(obj, ['name', 'unknown']) is None
    assert extract_nested_value({'birth': None}, ['birth', 'date']) is None


def test_process_dictionary_with_config():
    person = {
        'id': '745',
        'knownName': {'en': 'A. Michael Spence'},
        'gender': 'male'
    }

    config = {
        'id': (['id'], int),
        'name': ['knownName', 'en'],
        'gender': ['gender']
    }

    result = process_dictionary_with_config(person, config)

    assert result == {
        'id': 745,
        'name': 'A. Michael Spence',
        'gender': 'male'
    }


def test_process_dictionary_missing_values():
    person = {'id': '745'}
    config = {'id': (['id'], int), 'name': ['knownName', 'en']}

    result = process_dictionary_with_config(person, config)

    assert result['id'] == 745
    assert result['name'] is None


def test_process_list_of_dicts_with_config():
    people = [
        {'id': '1', 'name': 'John'},
        {'id': '2', 'name': 'Anna'}
    ]

    config = {'id': (['id'], int), 'name': ['name']}
    result = process_list_of_dicts_with_config(people, config)

    assert result == [
        {'id': 1, 'name': 'John'},
        {'id': 2, 'name': 'Anna'}
    ]


def test_create_processor():
    config = {'id': (['id'], int), 'name': ['name']}
    processor = create_processor(config)

    result = processor({'id': '10', 'name': 'John'})

    assert result == {'id': 10, 'name': 'John'}


def test_create_list_processor():
    config = {'id': (['id'], int)}
    processor = create_processor(config, list_processor=True)

    result = processor([{'id': '1'}, {'id': '2'}])

    assert result == [{'id': 1}, {'id': 2}]
