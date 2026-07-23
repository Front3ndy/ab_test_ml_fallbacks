from get_data import load_history, load_hotels, load_users

from fallbacks.fallback_executor import fallback_executor
from experiment_runner import ExperimentRunner

import csv
import os


def save_to_csv(columns, models, name):
    events_prob = ['recommendation_shown', 'hotel_click', 'hotel_booking', 'session_end']
    with open(os.path.join('ab_result_csv', f'{name}.csv'), mode='w', encoding='utf-8', newline='') as f_o:
        writer = csv.DictWriter(f_o, fieldnames=columns)
        writer.writeheader()

        if name != 'events':
            for model in models:
                row = model.model_dump(include=set(columns))
                writer.writerow(row)
        else:
            for model_list in models:
                for index, model in enumerate(model_list):
                    if model:
                        row = model.model_dump(include=set(columns))
                        writer.writerow(row)
                    else:
                        if index in [1, 2]:
                            row = {
                                'session_id': model_list[0].session_id,
                                'timestamp': None,
                                'event_type': events_prob[index],
                                'hotel_id': None
                                }
                            writer.writerow(row)

def main():
    cities = [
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

    users = load_users()
    hotels = load_hotels()
    user_history = load_history()
    experiment_runner = ExperimentRunner(
        users=users,
        hotels=hotels,
        history=user_history,
        cities=cities
    )
    experiment_runner.run()
    
    session_col = ['session_id', 'user_id', 'city', 'fallback_type']
    event_col = ['session_id', 'timestamp', 'event_type', 'hotel_id']
    session_result_col = ['session_id', 'recommendation_count', 'click_count', 'has_booking', 'booking_count', 'returned_next_day', 'session_duration_sec']

    save_to_csv(session_col, experiment_runner.sessions, 'sessions')
    save_to_csv(event_col, experiment_runner.events, 'events')
    save_to_csv(session_result_col, experiment_runner.session_results, 'results')

    

if __name__ == '__main__':
    main()
