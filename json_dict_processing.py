def extract_nested_value(obj, keys):
    """ 
    Функция extract_nested_value возвразает значение из вложенного словаря 
    по цепочке ключей. Если такого ключа в словаре нет, то возвразается None 
    """

    for key in keys:
        if not isinstance(obj, dict) or key not in obj:
            return None
        obj = obj[key]
    return obj


def process_dictionary_with_config(dictionary, config):
    """ 
    Функция result_dict_person возвразает словарь с атрибутами из переданного config для dictionary 
    """

    result_dict_person = {}

    for key, path in config.items():

        if isinstance(path, list):
            char_value = extract_nested_value(dictionary, path)

        elif isinstance(path, tuple):
            char_value = extract_nested_value(dictionary, path[0])

            if char_value is not None:
                char_value = path[1](char_value)

        result_dict_person[key] = char_value

    return result_dict_person

def process_list_of_dicts_with_config(list_of_dicts, config):
    """
    Обрабатывает список словарей, используя функцию process_dictionary_with_config
    """
    result_dict_people = [
        process_dictionary_with_config(person_dict, config) 
        for person_dict 
        in list_of_dicts
        ]
    return result_dict_people


def create_processor(config, list_processor=False):
    """
    Создает процессор с предопределенными конфигурациями
    """

    if list_processor:
        def processor(data):
            return process_list_of_dicts_with_config(data, config)

    else:
        def processor(data):
            return process_dictionary_with_config(data, config)

    return processor
