import csv
import random
from faker import Faker
from datetime import datetime

fake = Faker('uk_UA')

male_patr = [
    "Іванович", "Петрович", "Олександрович", "Сергійович", "Андрійович",
    "Васильович", "Миколайович", "Юрійович", "Дмитрович", "Олегович",
    "Романович", "Віталійович", "Богданович", "Тарасович", "Ігорович",
    "Степанович", "Максимович", "Євгенович", "Артемович", "Павлович"
]

female_patr = [
    "Іванівна", "Петрівна", "Олександрівна", "Сергіївна", "Андріївна",
    "Василівна", "Миколаївна", "Юріївна", "Дмитрівна", "Олегівна",
    "Романівна", "Віталіївна", "Богданівна", "Тарасівна", "Ігорівна",
    "Степанівна", "Максимівна", "Євгенівна", "Артемівна", "Павлівна"
]

def generate_data():
    data = []

    for _ in range(500):
        gender = random.choices(["M", "F"], weights=[60, 40])[0]

        if gender == "M":
            last = fake.last_name_male()
            first = fake.first_name_male()
            patr = random.choice(male_patr)
        else:
            last = fake.last_name_female()
            first = fake.first_name_female()
            patr = random.choice(female_patr)

        birth = fake.date_between(start_date='-80y', end_date='-13y')

        data.append([
            last, first, patr, gender, birth
        ])

    return data


def save_csv(data):
    with open("employees.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження"])
        writer.writerows(data)


if __name__ == "__main__":
    data = generate_data()
    save_csv(data)
    print("CSV створено!")