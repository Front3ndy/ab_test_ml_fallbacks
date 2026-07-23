from collections import Counter
from typing import List

from data_models.user_data import User, UserHistory
from data_models.trip import Hotel


def tag_based_fallback(user: User, history: UserHistory, hotels: Hotel, top_k=5):
    """
        Простые рекомендации по тегам
    """
    user_tags = set(user.interests)

    history_tags = []
    for item in history:
        history_tags.extend(item.tags_searched)

    top_history_tags = {tag for tag, _ in Counter(history_tags).most_common(5)}

    all_tags = user_tags | top_history_tags

    scored_hotels = []

    for hotel in hotels:
        overlap = len(all_tags & set(hotel.tags))
        score = overlap + hotel.attendance * 0.01
        scored_hotels.append((hotel, score))

    scored_hotels.sort(key=lambda x: x[1], reverse=True)

    return [hotel for hotel, _ in scored_hotels[:top_k]]