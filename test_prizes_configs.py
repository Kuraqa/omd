from prizes_configs import PRIZE_CONFIG, prize_processor


def test_prize_config():
    prize = {
        'prizeAmount': 10000000,
        'prizeAmountAdjusted': 15547541,
        'awardYear': '2001',
        'category': {'en': 'Economic Sciences'},
        'prizeStatus': 'received'
    }

    processor = prize_processor()
    result = processor([prize])

    assert result == [{
        'prize_amount': 10000000,
        'prize_amount_adjusted': 15547541,
        'award_year': 2001,
        'category_en': 'Economic Sciences',
        'prize_status': 'received'
    }]


def test_prize_missing_values():
    processor = prize_processor()
    result = processor([{'awardYear': '2001'}])

    assert result[0]['award_year'] == 2001
    assert result[0]['prize_amount'] is None
    assert result[0]['category_en'] is None


def test_prize_config_keys():
    assert set(PRIZE_CONFIG.keys()) == {
        'prize_amount',
        'prize_amount_adjusted',
        'award_year',
        'category_en',
        'prize_status'
    }
