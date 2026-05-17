"""Main module for launching the accounting program."""

import datetime

from application.db.people import get_employees
from application.salary import calculate_salary


if __name__ == '__main__':
    current_date = datetime.date.today()

    print(f'Текущая дата: {current_date}')

    calculate_salary()
    get_employees()