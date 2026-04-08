import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def calculate_age(birth):
    today = datetime.today()
    return today.year - birth.year


def main():
    try:
        df = pd.read_csv("employees.csv")
        print("Ok")
    except:
        print("Помилка відкриття CSV")
        return

    df["Дата народження"] = pd.to_datetime(df["Дата народження"])
    df["Вік"] = df["Дата народження"].apply(calculate_age)

    # Стать
    gender_counts = df["Стать"].value_counts()
    print(gender_counts)

    gender_counts.plot(kind='bar')
    plt.title("Стать")
    plt.show()

    # Вік
    bins = [0, 18, 45, 70, 200]
    labels = ["<18", "18-45", "45-70", "70+"]
    df["Категорія"] = pd.cut(df["Вік"], bins=bins, labels=labels)

    age_counts = df["Категорія"].value_counts()
    print(age_counts)

    age_counts.plot(kind='bar')
    plt.title("Вікові категорії")
    plt.show()


if __name__ == "__main__":
    main()