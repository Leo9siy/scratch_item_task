from dataclasses import dataclass, asdict

import requests
from bs4 import BeautifulSoup

from take.models import Good, Characteristic, Photo

URL = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"


@dataclass
class Item:
    title: str
    color: str
    memory: str
    seller: str
    price: int
    lower_price: int | None
    photo_links: list[str]
    code: str
    reviews_count: str
    seria_num: str
    diagonal_screen: str
    screen_resolution: str
    characteristics: list[str]


def save_results():
    item = getItem(URL)

    if item:
        try:
            characteristics = []

            for character in item.characteristics:
                characteristic = Characteristic(name=character)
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

        except Exception as e:
            print(e)


def getItem(url: str) -> Item | None:
    response = requests.get(url)

    try:
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error with handle to Site: {e}")
        return None

    html_page = response.text

    page_parser = BeautifulSoup(html_page, "lxml")  # html.parser

    title_element = page_parser.select_one("h1.desktop-only-title")
    title_text = title_element.get_text(strip=True) if title_element else None

    color_element = page_parser.select_one("div.slice")
    color = color_element["style"].split(": ")[-1] if color_element else None

    memory_element = page_parser.select_one(
        "div.series-item.series-characteristic.current > a"
    )
    memory_text = memory_element.get_text(strip=True) if memory_element else None

    seller_element = page_parser.select_one("ul.br-breadcrumbs-list > li > a")
    seller_text = seller_element.get_text(strip=True) if seller_element else None

    price_element = page_parser.select_one("div.price-wrapper > span")
    price_text = (
        price_element.get_text(strip=True).replace(" ", "") if price_element else None
    )

    lower_element = page_parser.select_one("div.price-wrapper > span.red-price")
    lower_price_text = None
    if lower_element is not None:
        lower_price_text = lower_element.get_text(strip=True)
        price_text, lower_price_text = lower_price_text, price_text

    photo_elements = page_parser.select("img.br-main-img")
    photo_links = [photo_element["src"] for photo_element in photo_elements]

    code_element = page_parser.select_one(".br-pr-code-val")
    code_text = code_element.text if code_element else None

    count_of_reviews_element = page_parser.select_one("a[href='#reviews-list'] > span")
    count_of_reviews = (
        count_of_reviews_element.get_text(strip=True)
        if count_of_reviews_element
        else None
    )

    seria_element = page_parser.select(
        "div.br-pr-chr-item:last-child div:nth-last-child(2) > span"
    )
    seria_nummer = seria_element[-1].get_text(strip=True) if seller_element else None

    diagonal_screen_element = page_parser.select_one(
        ".br-pr-chr-item:nth-child(2) > :nth-child(2) > :nth-child(2) a"
    )
    diagonal_screen = (
        diagonal_screen_element.get_text(strip=True)
        if diagonal_screen_element
        else None
    )

    screen_resolution_element = page_parser.select_one(
        ".br-pr-chr-item:nth-child(2) > :nth-child(2) > :nth-child(3) a"
    )
    screen_resolution = (
        screen_resolution_element.text if screen_resolution_element else None
    )

    characteristic_elements = page_parser.select(
        "div.br-pr-chr > div.br-pr-chr-item > div > div > span:first-child"
    )
    characteristics = [
        characteristic.text for characteristic in characteristic_elements
    ]

    return Item(
        title=title_text,
        color=color,
        memory=memory_text,
        seller=seller_text,
        price=int(price_text),
        lower_price=int(lower_price_text) if lower_price_text else None,
        photo_links=photo_links,
        code=code_text,
        reviews_count=count_of_reviews,
        seria_num=seria_nummer,
        diagonal_screen=diagonal_screen,
        screen_resolution=screen_resolution,
        characteristics=characteristics,
    )
