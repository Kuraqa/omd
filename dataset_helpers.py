def filter_data(data, conditions):

    result = []

    for item in data:
        matches = True

        for attribute, condition in conditions.items():
            value = item.get(attribute)

            if callable(condition):
                if not condition(value):
                    matches = False
                    break
            elif value != condition:
                matches = False
                break

        if matches:
            result.append(item)

    return result


def group_by_attributes(data, attributes):

    groups = {}

    for item in data:
        key = tuple(item.get(attribute) for attribute in attributes)

        if key not in groups:
            groups[key] = []

        groups[key].append(item)

    return groups


def apply_aggregation(groups, metric, aggregation_func):

    result = {}

    for group_key, items in groups.items():
        values = [
            item.get(metric)
            for item in items
            if isinstance(item.get(metric), (int, float))
        ]

        if values:
            result[group_key] = aggregation_func(values)
        else:
            result[group_key] = None

    return result
