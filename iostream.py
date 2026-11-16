"""Custom input_output stream"""

# SPDX-License-Identifier: GPL-3.0-only

import json
import os


def create(database):
    """Create database"""
    with open(database, "w", encoding="UTF-8"):
        data = {}
        print(f"{database} initialised")
        save_data(data, database)
        return {}


def fix_file(database):
    """Fix corrupted files"""
    try:
        with open(database, "r", encoding="UTF-8") as file:
            return dict(json.load(file))
    except json.JSONDecodeError:
        print(f"'{database}' was corrupted or malformed. Re-initializing...")
        return create(database)
    except FileNotFoundError:
        print(f"'{database}' was non-existent. Initialising...")
        return create(database)

def load_data(database):
    """Load database"""
    if os.path.exists(database):
        with open(database, "r", encoding="UTF-8") as file:
            return dict(json.load(file))
    create(database)
    return {}


def save_data(data, database):
    """Save database"""
    with open(database, "w", encoding="UTF-8") as file:
        json.dump(data, file)
        return {}


def remove(user, database):
    """Deletes user by name"""
    data = load_data(database)
    for identifier in data:
        if data[identifier]["Name"] == user:
            del data[identifier]
            break
    print(f"{user} deleted")
    return save_data(data, database)
