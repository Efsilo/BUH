import random

def get_employees():
    name_list = ["Петя Еплищев", "Федор Залупенко", "Анна Вротобралова"]
    a = random.randint(0, 2)
    return name_list[a]
