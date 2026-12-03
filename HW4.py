import json
import keyword


class Advert:
    def __init__(self, mapping, is_root=True):
        if is_root and 'title' not in mapping:
            raise ValueError('Обязательный атрибут `title` не передан')
        if is_root:
            self._price = 0

        for key, value in mapping.items():
            if is_root and key == 'price':
                self.price = value
                continue
            attr = key + '_' if keyword.iskeyword(key) else key
            setattr(self, attr, self.create_sub_attribute(value))

    @staticmethod
    def create_sub_attribute(value):
        if isinstance(value, dict):
            return Advert(value, is_root=False)
        if isinstance(value, list):
            return [Advert.create_sub_attribute(v) for v in value]
        return value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('Цена принимает только неотрицательные числа')
        self._price = value

    def __str__(self):
        return f'{self.title} | {self.price} ₽'


class ColorizeMixin:
    def __str__(self):
        return f'\x1b[{self.repr_color_code}m{super().__str__()}\x1b[0m'


# Через super() вызывается Advert.__str__, потому что в MRO ColoredAdvert
# следующим после ColorizeMixin идёт Advert.
class ColoredAdvert(ColorizeMixin, Advert):
    repr_color_code = 33


class Message:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.text


class GreenMessage(ColorizeMixin, Message):
    repr_color_code = 32


if __name__ == '__main__':
    listing = json.loads('''{
        "title": "Вельш-корги",
        "price": 1000,
        "class": "dogs",
        "location": {"address": "Тишково"},
        "photos": [{"url": "https://example.com/corgi.jpg"}]
    }''')
    ad = Advert(listing)
    assert ad.location.address == 'Тишково'
    assert ad.photos[0].url == 'https://example.com/corgi.jpg'
    assert ad.class_ == 'dogs'

    free_ad = Advert({'title': 'Учебник'})
    assert free_ad.price == 0
    free_ad.price = 200
    assert free_ad.price == 200

    assert str(ad) == 'Вельш-корги | 1000 ₽'
    assert str(free_ad) == 'Учебник | 200 ₽'
    assert str(ColoredAdvert(listing)) == '\x1b[33mВельш-корги | 1000 ₽\x1b[0m'
    assert str(GreenMessage('Ок')) == '\x1b[32mОк\x1b[0m'

    try:
        Advert({})
        assert False
    except ValueError:
        pass

    try:
        Advert({'title': 'Тест', 'price': -1})
        assert False
    except ValueError:
        pass

    try:
        free_ad.price = -100
        assert False
    except ValueError:
        assert free_ad.price == 200
