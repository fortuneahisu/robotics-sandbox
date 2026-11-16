"""Calculates age, precise to days"""

# SPDX-License-Identifier: GPL-3.0-only

import datetime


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
            if int(age_split[1]) in [4, 6, 9, 11]:
                if int(age_split[0]) > 30:
                    print(f"This month doesn't have {age_split[0]} days")
                    continue
                if int(age_split[0]) < 1:
                    print(f"No month has {age_split[0]} days")
                    continue
            if int(age_split[1]) in [1, 3, 5, 7, 8, 10, 12]:
                if int(age_split[0]) > 31:
                    print(f"This month doesn't have {age_split[0]} days")
                    continue
                if int(age_split[0]) < 1:
                    print(f"No month has {age_split[0]} days")
                    continue
            if int(age_split[1]) == 2:
                if int(age_split[0]) > 28 and int(age_split[2]) % 4 != 0:
                    print(
                        f"February doesn't have up to {age_split[0]} days in {age_split[2]}"
                    )
                    continue
                if int(age_split[0]) > 29 and int(age_split[2]) % 4 == 0:
                    print(
                        f"February doesn't have up to {age_split[0]} days in {age_split[2]}"
                    )
                    continue
                if int(age_split[0]) < 1:
                    print(f"No month has {age_split[0]} days")
                    continue
            break
        except ValueError as err:
            print(err)
            continue
        except IndexError:
            print("You didn't input day, month or year")
            continue
    return birthday(int(age_split[2]), int(age_split[1]), int(age_split[0]))


if __name__ == "__main__":
    birthday_ui()
