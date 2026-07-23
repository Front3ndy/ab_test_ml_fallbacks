from typing import List
from datetime import datetime

from .simulator_models import Session, Event, SessionResult
from data_models.user_data import User, UserHistory
from data_models.trip import Hotel

import numpy as np


class BehaviorModel:

    def simulate(
            self,
            session: Session,
            user: User,
            history: List[UserHistory],
            recommendations: List[Hotel]
    ) -> tuple[SessionResult, List[Event | None]]:
        relevance = self._calculate_relevance(user, history, recommendations)
        click_count = self._simulate_clicks(relevance)
        booking = self._simulate_booking(click_count, relevance)
        is_return = self._simulate_return(booking[0], relevance)
        
        click_event = None
        booking_event = None
        events = []
        relevance_event = Event(
            session_id=session.session_id,
            timestamp=datetime.now(),
            event_type='recommendation_shown',
            hotel_id=None
        )
        events.append(relevance_event)
        
        if click_count > 0: 
            click_event = Event(
                session_id=session.session_id,
                timestamp=datetime.now(),
                event_type='hotel_click',
                hotel_id=None
            )
            events.append(click_event)
        if booking[0]:    
            booking_event = Event(
                session_id=session.session_id,
                timestamp=datetime.now(),
                event_type='hotel_booking',
                hotel_id=None
            )
            events.append(booking_event)

        end_event = Event(
            session_id=session.session_id,
            timestamp=datetime.now(),
            event_type='session_end',
            hotel_id=None
        )
        events.append(end_event)

        duration = 20 + click_count * np.random.randint(10, 40)
        session_result = SessionResult(
            session_id=session.session_id,
            recommendation_count=len(recommendations),
            click_count=click_count,
            has_booking=booking[0],
            booking_count=booking[1],
            returned_next_day=is_return,
            session_duration_sec=duration
        )
        return session_result, [relevance_event, click_event, booking_event, end_event]

    def _calculate_relevance(self, user, history, recommendations):
        interests = user.interests
        budget = user.budget
        tags_searched = set([tag for rtags in [tags.tags_searched for tags in history] for tag in rtags])
        relevance_scores = []
        for hotel in recommendations:
            interests_score = len(list(set(interests).intersection(hotel.tags))) / len(interests)
            budget_score = int(budget[:-2] == hotel.price_level[:-2]) # Обрубает хвосты: например, средняя и средний будут как сред и средн
            history_score = len(list(tags_searched.intersection(hotel.tags)))
            history_score = history_score / max(len(tags_searched), 1)
            hotel_rating_score = hotel.rating / 5
            relevance_score = 0.4*interests_score + 0.3*budget_score + 0.2*history_score + 0.1*hotel_rating_score
            relevance_scores.append(relevance_score)
        return round(np.mean(relevance_scores), 2)

    def _simulate_clicks(self, relevance):
        click_probability = 0.2 + 0.6 * relevance
        clicked = np.random.random() < click_probability
        if clicked:
            max_clicks = max(1, round(relevance * 5))
            click_count = np.random.randint(1, max_clicks + 1)
            return click_count
        else:
            return 0

    def _simulate_booking(self, click_count, relevance):
        if click_count == 0:
            return False, 0
        booking_probability = 0.1 + 0.5 * relevance
        if np.random.random() < booking_probability:
            booking_count = np.random.randint(1, 3)
            return True, booking_count
        else:
            return False, 0

    def _simulate_return(self, has_booking, relevance):
        if has_booking:
            return np.random.random() < 0.8
        else:
            probability = 0.3 + 0.3 * relevance
            return np.random.random() < probability