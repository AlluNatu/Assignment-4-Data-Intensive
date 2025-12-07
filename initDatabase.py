import pymongo
import sqlite3
import time
from rich import print

client = pymongo.MongoClient("mongodb://localhost:27017/")
mongo_db = client["CoffeeApp"]

connection = sqlite3.connect("assignment.db")
cur = connection.cursor()

SHARED = ["Beans", "BrewMethods", "Equipment"]
MONGO_ONLY = ["RoastLevel", "Cafes"]
SQL_ONLY = ["Users", "PaymentMethods"]


def initialize_sqlite():
    print("\nInitializing SQLite...")
    for table in SHARED + SQL_ONLY:
        cur.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {table} (id INTEGER PRIMARY KEY, string TEXT)
            """
        )
        cur.execute(f"DELETE FROM {table}")
    connection.commit()
    cur.execute(
        """INSERT OR REPLACE INTO Beans (id, string) VALUES
            (3, 'Arabica'),
            (4, 'Robusta')
        """)
    cur.execute(
        """INSERT OR REPLACE INTO BrewMethods (id, string) VALUES
            (1, 'Espresso'),
            (2, 'Pour Over')
        """
    )
    cur.execute(
        """INSERT OR REPLACE INTO Users (id, string) VALUES
            (1, 'Alice'),
            (2, 'Bob')
        """
    )
    cur.execute(
        """INSERT OR REPLACE INTO PaymentMethods (id, string) VALUES
            (1, 'Credit Card'),
            (2, 'PayPal')
        """
    )
    cur.execute(
        """INSERT OR REPLACE INTO Equipment (id, string) VALUES
            (1, 'Grinder'),
            (2, 'Moka Pot')
        """
    )
    connection.commit()
    print("[green]✓ SQLite init done")


def initialize_mongo():
    print("\nInitializing MongoDB...")

    for col in SHARED + MONGO_ONLY:
        mongo_db[col].delete_many({})

    mongo_db["RoastLevel"].insert_many([
        {"id": 1, "string": "Light"},
        {"id": 2, "string": "Medium"},
        {"id": 3, "string": "Dark"}
    ])
    mongo_db["Cafes"].insert_many([
        {"id": 1, "string": "Cafe A"},
        {"id": 2, "string": "Cafe B"}
    ])

    mongo_db["Beans"].insert_many([
        {"id": 1, "string": "Crema"},
        {"id": 2, "string": "Peach Fermented"}
    ])
    mongo_db["BrewMethods"].insert_many([
        {"id": 3, "string": "French Press"},
        {"id": 4, "string": "Cold Brew"}
    ])

    mongo_db["Equipment"].insert_many([
        {"id": 3, "string": "Espresso Machine"},
        {"id": 4, "string": "AeroPress"}
    ])
    print("[green]✓ Mongo init done")


def initialize_databases():
    print("[bold]Starting database initialization...")
    time.sleep(0.5)

    initialize_sqlite()
    initialize_mongo()

    print("\n[bold green]All databases initialized!")


if __name__ == "__main__":
    initialize_databases()
