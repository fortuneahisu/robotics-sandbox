"""A complete program of my current 'glitch OS'"""

import datetime

from iostream import fix_file, load_data, save_data  # , remove


def birthday(yyyy, mm, dd):
    year = int(datetime.datetime.now().strftime("%Y"))
    month = int(datetime.datetime.now().strftime("%m"))
    day = int(datetime.datetime.now().strftime("%d"))
    age_count = datetime.datetime(year, month, day) - datetime.datetime(yyyy, mm, dd)
    age_split = str(age_count).split()
    age_in_days = int(age_split[0])
    age_in_years = int(age_in_days // 365.25)
    remain_month_age = int(((age_in_days / 365.25) - (age_in_years)) * 12) // 1
    remain_week_age = (
        int(age_in_days - (age_in_years + (remain_month_age / 12)) * 365.25) // 7
    )
    remain_day_age = int(
        (
            ((age_in_days - (age_in_years + (remain_month_age / 12)) * 365.25) / 7)
            - remain_week_age
        )
        * 7
    )
    age = {
        "Years": age_in_years,
        "Months": remain_month_age,
        "Weeks": remain_week_age,
        "Days": remain_day_age,
    }
    return age


def birthday_UI():
    year = int(datetime.datetime.now().strftime("%Y"))
    age_split = []
    while True:
        try:
            age = input("Birthday [format: dd mm yyyy]: ")
            age_split = age.split()
            for bracket in age_split:
                bracket = int(bracket)
            if int(age_split[2]) > (year - 1):
                print("Negative aging I see")
                continue
            if int(age_split[1]) > 12:
                print(f"A year has 12 months, not up to {age_split[1]}")
                continue
            if int(age_split[0]) > 31:
                print(f"Which month has {age_split[0]} days? ")
                continue
            break
        except ValueError as err:
            print(err)
            continue
        except IndexError:
            print("You didn't input day, month or year")
            continue
    return birthday(int(age_split[2]), int(age_split[1]), int(age_split[0]))


def UTME_score_input():
    subject2 = input("2nd subject: ")
    subject3 = input("3rd subject: ")
    subject4 = input("4th subject: ")
    while True:
        try:
            english_score = int(input("English: "))
            subject2_score = int(input(f"{subject2.capitalize()}: "))
            subject3_score = int(input(f"{subject3.capitalize()}: "))
            subject4_score = int(input(f"{subject4.capitalize()}: "))
            break
        except ValueError as err:
            print(err)
            continue
    return {
        "English": english_score,
        f"{subject2.capitalize()}": subject2_score,
        f"{subject3.capitalize()}": subject3_score,
        f"{subject4.capitalize()}": subject4_score,
    }


def WASSCE_grade_input():
    subject2 = input("2nd subject: ")
    subject3 = input("3rd subject: ")
    subject4 = input("4th subject: ")
    subject5 = input("5th subject: ")
    subject6 = input("6th subject: ")
    subject7 = input("7th subject: ")
    subject8 = input("8th subject: ")
    subject9 = input("9th subject: ")
    while True:
        try:
            english_grade = input("English: ")
            subject2_grade = input(f"{subject2.capitalize()}: ").upper()
            subject3_grade = input(f"{subject3.capitalize()}: ").upper()
            subject4_grade = input(f"{subject4.capitalize()}: ").upper()
            subject5_grade = input(f"{subject5.capitalize()}: ").upper()
            subject6_grade = input(f"{subject6.capitalize()}: ").upper()
            subject7_grade = input(f"{subject7.capitalize()}: ").upper()
            subject8_grade = input(f"{subject8.capitalize()}: ").upper()
            subject9_grade = input(f"{subject9.capitalize()}: ").upper()
            grade = {
                "English": english_grade,
                subject2.capitalize(): subject2_grade,
                subject3.capitalize(): subject3_grade,
                subject4.capitalize(): subject4_grade,
                subject5.capitalize(): subject5_grade,
                subject6.capitalize(): subject6_grade,
                subject7.capitalize(): subject7_grade,
                subject8.capitalize(): subject8_grade,
                subject9.capitalize(): subject9_grade,
            }
            for subject in grade:
                if grade[subject] not in [
                    "A1",
                    "B2",
                    "B3",
                    "C4",
                    "C5",
                    "C6",
                    "D7",
                    "E8",
                    "F9",
                ]:
                    print(f"{subject} should be graded correctly")
            continue
        except ValueError as err:
            print(err)
            continue
    return grade


def scrapper():
    information = "information.json"
    fix_file(information)
    firstname = input("First name: ").capitalize()
    surname = input("Surname: ").capitalize()
    middlename = input("Middle name: ").capitalize()
    info = load_data(information)
    info = {
        "Name": f"{surname} {firstname} {middlename}",
        "Age": birthday_UI(),
        "Choice of institution": input("Choice of institution: "),
        "UTME score": UTME_score_input(),
        "GCE grade": WASSCE_grade_input(),
        "WAEC grade": WASSCE_grade_input(),
        "equipment": {
            "laptop": "HP Envy x360 2-in-1 laptop 15-fe1073cl",
            "earbuds": "Redmi Buds 6 play",
        },
        "prospective_additions": {
            "earbuds": "Oneplus Buds 3",
            "mouse": "Logitech M650",
        },
    }
    save_data(info, information)
    print("DONE")


if __name__ == "__main__":
    scrapper()
