from fallbacks.cosine_fallback import cosine_fallback
from fallbacks.random_fallback import random_fallback
from fallbacks.tag_fallback import tag_based_fallback


def fallback_orchestrator(user, history, hotels):
    """
        Тут реализована логика деградации сложности рекомендации в сулчае ошибок
        Изначально оркестратор пытается выполнить более надежные поиск по косинусному сходству.
        В случае отсутствия данных, истории, проваливается в более простые fallback-и 
    """
    try:
        return {
            'result': cosine_fallback(user, hotels, history),
            'src': 'cosine'
            }
    except ValueError:
        try:
            return tag_based_fallback(user, history, hotels)
        except Exception as e:
            return random_fallback(hotels)