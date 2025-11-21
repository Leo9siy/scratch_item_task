from django.db import models


class Good(models.Model):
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

    def __str__(self):
        return self.title
