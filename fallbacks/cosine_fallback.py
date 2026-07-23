from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from typing import List

from data_models.user_data import User, UserHistory
from data_models.trip import Hotel


def vectorize_corpus(corpus: List[str]):
    vectorizer = CountVectorizer()
    vectors = vectorizer.fit_transform(corpus)
    return cosine_similarity(vectors[0:1], vectors[1:]).flatten()

def cosine_fallback(
        user: User, 
        hotels: List[Hotel], 
        history: List[UserHistory], 
        top_k: int = 5):
    
    """
        Наиболее надежный вариант поиска для выдачи рекомендаций
        Реализует поиск по схожим векторам
    """

    user_interests = list(user.interests)

    for history_item in history:
        user_interests.extend(history_item.tags_searched)

    interests_to_text = ' '.join(user_interests)
    hotels_to_text = [' '.join(hotel.tags) for hotel in hotels]

    # для удобства поиска по векторам, всё сливается в один корпус
    corpus = [interests_to_text] + hotels_to_text

    similarity = vectorize_corpus(corpus=corpus)

    scored_hotels = list(zip(hotels, similarity))
    scored_hotels.sort(key=lambda x: x[1], reverse=True)

    return[hotel for hotel, _ in scored_hotels[:top_k]]


