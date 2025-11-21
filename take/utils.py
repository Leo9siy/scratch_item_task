from dataclasses import dataclass
from decimal import Decimal

import requests
from bs4 import BeautifulSoup
import re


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


def getItem(url: str) -> Item | None:
    response = requests.get(URL)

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
    links = [photo_element["src"] for photo_element in photo_elements]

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
        title_text,
        color,
        memory_text,
        seller_text,
        int(price_text),
        int(lower_price_text) if lower_price_text else None,
        links,
        code_text,
        count_of_reviews,
        seria_nummer,
        diagonal_screen,
        screen_resolution,
        characteristics,
    )


print(getItem(URL))
