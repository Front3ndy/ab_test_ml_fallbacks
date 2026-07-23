import random

from simulator.session_generation import register_session
from simulator.BehaviorModel import BehaviorModel
from fallbacks.fallback_executor import fallback_executor

city = [
    "Москва",
    "Мурманск",
    "Санкт-Петербург",
    "Казань",
    "Иркутск",
    "Сочи",
    "Екатеринбург",
    "Краснодар",
    "Красная Поляна",
    "Владивосток",
    "Нижний Новгород",
    "Анапа",
    "Новосибирск",
    "Суздаль",
    "Ялта",
    "Омск",
    "Архангельск",
    "Кисловодск",
    "Волгоград",
    "Ростов-на-Дону"
]

def filter_hotels_by_city(hotels, city):
    """
        Фильтр по городам для облечения оркестарции
    """
    return [hotel for hotel in hotels if hotel.city.lower() == city.lower()]

class ExperimentRunner:
    
    def __init__(self, users, hotels, history, cities):
        self.users = users
        self.hotels = hotels
        self.history = history
        self.cities = cities
        self.behavior_model = BehaviorModel()

        self.sessions = []
        self.session_results = []
        self.events = []

    def run(self, sessions_count:int=1000):
        for session_id in range(sessions_count):
            session, session_result, event = self._session_simulate(session_id)
            self.sessions.append(session)
            self.session_results.append(session_result)
            self.events.append(event)

    def _session_simulate(self, session_id):
        user = random.choice(self.users)
        city = random.choice(self.cities)
        user_history = list(filter(lambda history_obj: history_obj.user_id == user.id, self.history))
        filtered_hotels = filter_hotels_by_city(hotels=self.hotels, city=city)
        user_group = self.assign_group(user.id)
        rec_hotels = fallback_executor(
            user=user, 
            history=user_history,
            hotels=filtered_hotels,
            method=user_group
            )
        session = register_session(
            session_id=session_id,
            user_id=user.id,
            city=city,
            fallback_type=user_group
        )
        session_result, events = self.behavior_model.simulate(
            session=session,
            user=user,
            history=user_history,
            recommendations=rec_hotels
        )
        return session, session_result, events

    @staticmethod
    def assign_group(user_id: int):
        groups = {
            0: "cosine",
            1: "tag",
            2: "random"
        }

        return groups[user_id % 3]        
