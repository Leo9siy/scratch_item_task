import requests
from bs4 import BeautifulSoup


def search_tag(page_parser, block: str, name: str) -> str | None:
    for element in page_parser.select(block):

        for inside in element.select("div"):

            element1 = inside.select_one("div > span")
            element2 = inside.select_one("div > span:nth-of-type(2)")

            if element1 and element1.get_text(strip=True).find(name) != -1:
                if element2.select("a"):
                    return element2.select_one("a").get_text(strip=True) if element2 else None
                else:
                    return element2.get_text(strip=True) if element2 else None


def collect_tags(page_parser, block: str,
                 first_element="div > div > span",
                 second_element="div > div > span:nth-of-type(2) > a"
) -> dict | None:
    chars = {}

    for element in page_parser.select(block):
        # element1 = element.select("div > div > span")
        # element2 = element.select("div > div > span:nth-of-type(2) > a")
        element1 = element.select_one(first_element)
        element2 = element.select_one(second_element)

        if element1 and element2:
            chars[element1.get_text(strip=True)] = element2.get_text(strip=True)

    return chars


def getItem(url: str) -> dict | None:
    response = requests.get(url)

    try:
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error with handle to Site: {e}")
        return

    html_page = response.text
    page_parser = BeautifulSoup(html_page, "lxml")  # html.parser

    title_element = page_parser.select_one("h1.desktop-only-title")
    title_text = title_element.get_text(strip=True) if title_element else None

    colour = search_tag(page_parser, "div.br-pr-chr-item", "Колір")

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

    seria_nummer = search_tag(page_parser, "div.br-pr-chr-item", "Штрих")

    diagonal_screen = search_tag(page_parser, "div.br-pr-chr-item", "Діагональ екрану")

    screen_resolution = search_tag(page_parser, "div.br-pr-chr-item" ,"Роздільна здатність екрану")

    characteristics = collect_tags(page_parser, "div.br-pr-chr-item")

    return {
        "title": title_text,
        "colour": colour,
        "memory": memory_text,
        "seller": seller_text,
        "price": float(price_text) if price_element else None,
        "lower_price": float(lower_price_text) if lower_price_text else None,
        "photo_links": photo_links,
        "code": code_text,
        "reviews_count": count_of_reviews,
        "seria_num": seria_nummer,
        "diagonal_screen": diagonal_screen,
        "screen_resolution": screen_resolution,
        "characteristics": characteristics,
    }
