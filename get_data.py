import os

import json

from data_models.user_data import User, UserHistory
from data_models.trip import Hotel

PATH = os.path.join(os.path.dirname(__file__), '.', 'data')

def load_json(filename, model):
    """
        Просто получает данные из json документа
    """
    with open(os.path.join(PATH, filename), 'r', encoding='utf-8') as f:
        data = json.load(f)

    return [model(**item) for item in data]

def load_users():
    return load_json('user.json', User)

def load_hotels():
    return load_json('hotel.json', Hotel)

def load_history():
    return load_json('user_history.json', UserHistory)