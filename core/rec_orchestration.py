import asyncio

from typing import List
from data_models.trip import Hotel
from data_models.user_data import User, UserHistory

from model_error_emulator.inference_emulator import InferenceEmulator
from model_error_emulator.inference_models import InferenceStatus

from fallbacks.fallback_orchestrator import fallback_orchestrator


def filter_hotels_by_city(hotels, city):
    """
        Фильтр по городам для облечения оркестарции
    """
    return [hotel for hotel in hotels if hotel.city.lower() == city.lower()]


async def rec_orchestration(user: User, history: List[UserHistory], hotels: List[Hotel]):
    """
        Оркестратор инференса
        пытается выполнить запрос от эмулятора инфернеса
        Если запрос задерживается, выдает ошибку или низкую уверенность,
        то оркестратор проваливается в fallback
    """
    emulator = InferenceEmulator()
    try:
        inference = await asyncio.wait_for(emulator.emulate_inference(), timeout=3)

        if inference.inference_status == InferenceStatus.OK:
            return {
                'source': 'rec_sys',
                'result': hotels[:5]
            }
        
        return {
            'source': 'fallback',
            'result': fallback_orchestrator(
                user=user,
                history=history,
                hotels=hotels
            )
        }
    
    except asyncio.TimeoutError:
        return {
            'source': 'fallback',
            'result': fallback_orchestrator(
                user=user,
                history=history,
                hotels=hotels
            )
        }