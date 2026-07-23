import random


def random_fallback(users, history, hotels, top_k=5):
    """
        В случае отсутсвия истории пользователя или любых других ошибок
        Код проваливается в данный fallback, чтобы выдать наиболее популярные отели
    """

    top_hotels = sorted(hotels, key=lambda h: h.attendance, reverse=True)[:10]

    return random.sample(top_hotels, min(top_k, len(top_hotels)))