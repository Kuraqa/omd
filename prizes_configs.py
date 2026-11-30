from json_dict_processing import create_processor


PRIZE_CONFIG = {
    'prize_amount': ['prizeAmount'],

    'prize_amount_adjusted': ['prizeAmountAdjusted'],

    'award_year': (
        ['awardYear'],
        int
    ),

    'category_en': ['category', 'en'],

    'prize_status': ['prizeStatus'],

    'motivation_en': ['motivation', 'en']
}


def prize_processor():
    """
    Создает процессор из PRIZE_CONFIG
    """
    return create_processor(
        PRIZE_CONFIG,
        list_processor=True
    )
