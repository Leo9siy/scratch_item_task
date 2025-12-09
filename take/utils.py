URL = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"

def save_results():
    dict_item = getItem(URL)
    pprint(dict_item)
    
    if dict_item:
        characteristics = []

        for name, value in dict_item["characteristics"]:
            characteristic = Characteristic(name=name, value=value)
            characteristics.append(characteristic)

            characteristic.save()

        good = Good(
            title = item.title,
            color = item.color,
            memory = item.memory,
            seller = item.seller,
            price = item.price,
            lower_price = item.lower_price,

            code = item.code,
            reviews_count = item.reviews_count,
            seria_num = item.seria_num,
            diagonal_screen = item.diagonal_screen,
            screen_resolution = item.screen_resolution,
        )

        good.save()
        good.characteristics.set(characteristics)


        for link in item.photo_links:
            photo = Photo(
                link=link,
                item=good
            )
            photo.save()