import pandas as pd
from datetime import datetime

def calculate_age(birth):
    today = datetime.today()
    return today.year - birth.year


def main():
    try:
        df = pd.read_csv("employees.csv")
    except Exception as e:
        print("Помилка відкриття CSV:", e)
        return

    df["Дата народження"] = pd.to_datetime(df["Дата народження"])
    df["Вік"] = df["Дата народження"].apply(calculate_age)

    try:
        with pd.ExcelWriter("employees.xlsx", engine="openpyxl") as writer:

            df.to_excel(writer, sheet_name="all", index=False)

            df[df["Вік"] < 18].to_excel(writer, sheet_name="younger_18", index=False)
            df[(df["Вік"] >= 18) & (df["Вік"] <= 45)].to_excel(writer, sheet_name="18-45", index=False)
            df[(df["Вік"] > 45) & (df["Вік"] <= 70)].to_excel(writer, sheet_name="45-70", index=False)
            df[df["Вік"] > 70].to_excel(writer, sheet_name="older_70", index=False)

        print("Ok")

    except Exception as e:
        print("Помилка створення XLSX:", e)


if __name__ == "__main__":
    main()