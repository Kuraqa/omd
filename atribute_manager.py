def add_attribute(data, attribute_name, function):
    for item in data:
        item[attribute_name] = function(item)

    return data


def remove_attribute(data, attribute_name):
    for item in data:
        item.pop(attribute_name, None)

    return data


def update_attribute(data, attribute_name, function):
    for item in data:
        item[attribute_name] = function(item)

    return data
