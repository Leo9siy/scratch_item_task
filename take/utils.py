from pprint import pprint

from modules.item_parser import getItem
from take.models import Photo, Item, Characteristic

URL = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"

def save_results():
    dict_item = getItem(URL)
    pprint(dict_item)
    
    if dict_item:
        characteristics = []
        #
        # for name, value in dict_item["characteristics"].items():
        #     characteristic = Characteristic(name=name, value=value)
        #     characteristics.append(characteristic)
        #
        #     characteristic.save(force_insert=True)

        item = Item(
            title = dict_item["title"],
            colour = dict_item["colour"],
            memory = dict_item["memory"],
            seller = dict_item["seller"],
            price = dict_item["price"],
            lower_price = dict_item["lower_price"],

            code = dict_item["code"],
            reviews_count = dict_item["reviews_count"],
            seria_num = dict_item["seria_num"],
            diagonal_screen = dict_item["diagonal_screen"],
            screen_resolution = dict_item["screen_resolution"],
        )

        item.save(force_insert=True)
        item.characteristics.set(characteristics)


        for link in dict_item["photo_links"]:
            photo = Photo(
                link=link,
                item=item
            )
            photo.save(force_insert=True)