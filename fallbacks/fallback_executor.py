from fallbacks.cosine_fallback import cosine_fallback
from fallbacks.random_fallback import random_fallback
from fallbacks.tag_fallback import tag_based_fallback


def fallback_executor(user, history, hotels, method):
    if method == 'cosine':
        return cosine_fallback(user, hotels, history)
    if method == 'tag':
        return tag_based_fallback(user, history, hotels)
    if method == 'random':
        return random_fallback(user, history, hotels)