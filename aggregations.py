import statistics

def get_values(data, metric):
    return [
        item.get(metric)
        for item in data
        if isinstance(item.get(metric), (int, float))
    ]


def calculate_mean(data, metric):
    values = get_values(data, metric)
    return statistics.mean(values) if values else None


def calculate_median(data, metric):
    values = get_values(data, metric)
    return statistics.median(values) if values else None


def calculate_max(data, metric):
    values = get_values(data, metric)
    return max(values) if values else None


def calculate_min(data, metric):
    values = get_values(data, metric)
    return min(values) if values else None


def count_records(data):
    return len(data)


def count_unique(data, metric):
    return len({
        item.get(metric)
        for item in data
        if item.get(metric) is not None
    })


def top_n(data, metric, n=5, descending=True):
    valid_records = [
        item for item in data
        if isinstance(item.get(metric), (int, float))
    ]

    return sorted(
        valid_records,
        key=lambda item: item[metric],
        reverse=descending
    )[:n]


def aggregate_all(data, metric):
    values = get_values(data, metric)

    if not values:
        return {
            'count': 0, 'mean': None,
            'median': None, 'min': None,
            'max': None
        }

    return {
        'count': len(values),
        'mean': statistics.mean(values),
        'median': statistics.median(values),
        'min': min(values), 'max': max(values)
    }
