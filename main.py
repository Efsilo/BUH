from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

if __name__ == '__main__':
    current_date = datetime.now()
    emp = get_employees()
    salary = calculate_salary()
    print("Текущая дата и время", current_date)
    print(f"Зарплата для {emp}: {salary} рублей.")
