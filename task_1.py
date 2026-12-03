# Task 1 # 


from datetime import datetime
import random



def get_days_from_today (date):
    today = datetime.today().date()
    date = datetime.strptime(date, "%Y-%m-%d").date()
    return (today - date).days
print(get_days_from_today("2024-06-30"))
