"""An admission status simulator"""

import datetime

from iostream import fix_file, load_data, save_data


def birthday(yyyy, mm, dd):
    """Find the time from user's birth"""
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


def birthday_ui():
    """Birthday subfunction"""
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


def utme_score_input():
    """UTME score input"""
    print("-" * 22)
    print("UTME information input")
    print("-" * 22)
    print("First subject is automatically English")
    subject2 = input("2nd UTME subject: ")
    subject3 = input("3rd UTME subject: ")
    subject4 = input("4th UTME subject: ")
    while True:
        try:
            english_score = int(input("English: "))
            utme_scores = {
                "English": english_score,
                f"{subject2.capitalize()}": int(input(f"{subject2.capitalize()}: ")),
                f"{subject3.capitalize()}": int(input(f"{subject3.capitalize()}: ")),
                f"{subject4.capitalize()}": int(input(f"{subject4.capitalize()}: ")),
            }
            if utme_score_verification(utme_scores):
                utme_scores["Total"] = (
                    english_score
                    + utme_scores[subject2.capitalize()]
                    + utme_scores[subject3.capitalize()]
                    + utme_scores[subject4.capitalize()]
                )
                break
            print("One of your inputs has been deemed invalid")
            continue
        except ValueError as err:
            print(err)
            continue
    return utme_scores


def utme_score_verification(utme_scores):
    """UTME scores verification"""
    for subject in utme_scores:
        if utme_scores[subject] > 100:
            return False
        if utme_scores[subject] < 0:
            return False
    return True


def wassce_grade_input():
    """Grade input function"""
    print("-" * 24)
    print("5 relevant WAEC subjects")
    print("-" * 24)
    print("First subject is automatically English")
    subject2 = input("2nd subject: ")
    subject3 = input("3rd subject: ")
    subject4 = input("4th subject: ")
    subject5 = input("5th subject: ")
    while True:
        try:
            grade = {
                "English": input("English: ").upper(),
                subject2.capitalize(): input(f"{subject2.capitalize()}: ").upper(),
                subject3.capitalize(): input(f"{subject3.capitalize()}: ").upper(),
                subject4.capitalize(): input(f"{subject4.capitalize()}: ").upper(),
                subject5.capitalize(): input(f"{subject5.capitalize()}: ").upper(),
            }
            if wassce_grade_verification(grade):
                break
            print("Some of your grades are invalid")
            continue
        except ValueError as err:
            print(err)
            continue
    return grade


def wassce_grade_verification(grade):
    """Grade verification function"""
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
            return False
    return True


def eligibility_score(info):
    """Determine admission for user"""
    eligibility = 0
    eligibility += info["UTME score"]["Total"] / 5
    grade_matching = {
        "A1": 4,
        "B2": 3.25,
        "B3": 2.5,
        "C4": 1.75,
        "C5": 1,
        "C6": 0.25,
        "D7": 0,
        "E8": 0,
        "F9": 0,
    }
    for subject in info["WAEC grade"]:
        eligibility += grade_matching[info["WAEC grade"][subject]]
    return eligibility


def is_eligible(info):
    eligible = False
    if info["UTME score"]["Total"] < 180:
        return eligible
    for subject in info["WAEC grade"]:
        if info["WAEC grade"][subject] in ["D7", "E8", "F9"]:
            return eligible
    if info["Eligigbility Score"] < 50:
        return eligible
    eligible = True
    return eligible


def scrapper():
    """Final collector function"""
    firstname = input("First name: ").capitalize()
    surname = input("Surname: ").capitalize()
    middlename = input("Middle name: ").capitalize()
    information = f"{surname}_{firstname}_{middlename}.json"
    fix_file(information)
    info = load_data(information)
    info = {
        "Name": f"{surname} {firstname} {middlename}",
        "Age": birthday_ui(),
        "Choice of institution": input("Choice of institution: ").upper(),
        "UTME score": utme_score_input(),
        "WAEC grade": wassce_grade_input(),
    }
    info["UTME score"]["File Path"] = (
        f"C:\\Users\\mercy\\Downloads\\{surname}_{firstname}_{middlename}_Result_Slip.PDF"
    )
    info["Eligigbility Score"] = eligibility_score(info)
    info["Admission"] = True if is_eligible(info) else False
    save_data(info, information)
    print("DONE")


if __name__ == "__main__":
    scrapper()
