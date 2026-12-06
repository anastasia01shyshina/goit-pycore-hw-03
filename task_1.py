# Task 1 # 


from datetime import datetime
import random



def get_days_from_today (date):
    try:
        today = datetime.today().date()
        date = datetime.strptime(date, "%Y-%m-%d").date()
        return (today - date).days


    except  ValueError:
        return "Невірний формат дати. Використовуйте формат 'YYYY-MM-DD'."

print(get_days_from_today("2024-06-30"))
print(get_days_from_today("2024-32-30"))
print(get_days_from_today("30.06.2024"))