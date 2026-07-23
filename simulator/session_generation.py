from .simulator_models import Session


def register_session(
        session_id: int,
        user_id: int,
        city: str,
        fallback_type: str
) -> Session:
    return Session(
        session_id=session_id,
        user_id=user_id,
        city=city,
        fallback_type=fallback_type
    )