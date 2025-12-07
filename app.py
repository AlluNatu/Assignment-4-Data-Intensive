import pymongo
import sqlite3
import random
from initDatabase import initialize_databases
from rich import print


SHARED = ["Beans", "BrewMethods", "Equipment"]
MONGO_ONLY = ["RoastLevel", "Cafes"]
SQL_ONLY = ["Users", "PaymentMethods"]

connection = sqlite3.connect('assignment.db')
cur = connection.cursor()
client = pymongo.MongoClient("mongodb://localhost:27017/")

def update_database_data():
    chosen_db = client["CoffeeApp"]
    print("All collections in the database: [green]Beans, [green]BrewMethods, [green]Equipment, [green]RoastLevel, [green]Cafes, [green]Users, [green]PaymentMethods")
    chosen_collection = input("Enter the collection name to update data from: ")

    if chosen_collection in ("Beans", "BrewMethods", "Equipment"):
        collection = chosen_db[chosen_collection]
        print(f"\nAll documents in collection '{chosen_collection}':")
        for row in cur.execute(f"SELECT id, string FROM {chosen_collection}"):
            print(f"id: {row[0]}, string: {row[1]}")
        for instance in collection.find():
            print(f"id: {instance['id']}, string: {instance['string']}")
        chosen_id = int(input("Enter the id of the record/document you want to update: "))
        new_string = input("Enter the new string value: ")
        collection.update_one({"id": chosen_id}, {"$set": {"string": new_string}})
        cur.execute(f"UPDATE {chosen_collection} SET string = ? WHERE id = ?", (new_string, chosen_id))
        connection.commit()

    elif chosen_collection in ("RoastLevel", "Cafes"):
        collection = chosen_db[chosen_collection]
        print(f"\nAll documents in collection '{chosen_collection}':")
        for instance in collection.find():
            print(f"id: {instance['id']}, string: {instance['string']}")
        chosen_id = int(input("Enter the id of the record/document you want to update: "))
        new_string = input("Enter the new string value: ")
        collection.update_one({"id": chosen_id}, {"$set": {"string": new_string}})


    elif chosen_collection in ("Users", "PaymentMethods"):
        print(f"\nAll records in table '{chosen_collection}':")
        for row in cur.execute(f"SELECT id, string FROM {chosen_collection}"):
            print(f"id: {row[0]}, string: {row[1]}")
        chosen_id = int(input("Enter the id of the record/document you want to update: "))
        new_string = input("Enter the new string value: ")
        cur.execute(f"UPDATE {chosen_collection} SET string = ? WHERE id = ?", (new_string, chosen_id))
        connection.commit()

def print_database_data():
    chosen_db = client["CoffeeApp"]
    print("All collections in the database: [green]Beans, [green]BrewMethods, [green]Equipment, [green]RoastLevel, [green]Cafes, [green]Users, [green]PaymentMethods")
    chosen_collection = input("Enter the collection name to print data from: ")

    if chosen_collection in ("Beans", "BrewMethods", "Equipment"):
        collection = chosen_db[chosen_collection]
        print(f"\nAll documents in collection '{chosen_collection}':")
        for row in cur.execute(f"SELECT id, string FROM {chosen_collection}"):
            print(f"id: {row[0]}, string: {row[1]}")
        for instance in collection.find():
            print(f"id: {instance['id']}, string: {instance['string']}")
    elif chosen_collection in ("RoastLevel", "Cafes"):
        collection = chosen_db[chosen_collection]
        print(f"\nAll documents in collection '{chosen_collection}':")
        for instance in collection.find():
            print(f"id: {instance['id']}, string: {instance['string']}")
    elif chosen_collection in ("Users", "PaymentMethods"):
        print(f"\nAll records in table '{chosen_collection}':")
        for row in cur.execute(f"SELECT id, string FROM {chosen_collection}"):
            print(f"id: {row[0]}, string: {row[1]}")

def input_data_to_database():  
    chosen_db = client["CoffeeApp"]
    print("All collections in the database: [green]Beans, [green]BrewMethods, [green]Equipment, [green]RoastLevel, [green]Cafes, [green]Users, [green]PaymentMethods")
    chosen_collection = input("Enter the collection name to input data into: ")

    if chosen_collection in ("Beans", "BrewMethods", "Equipment"):
        given_string = input("Give text you want to input: ")
        chooser = random.randint(1, 2)
        if chooser == 1:
            collection = chosen_db[chosen_collection]
            collection.insert_one({"id": random.randint(1, 1000000), "string": given_string})
        else:
            cur.execute(
                f"""INSERT OR REPLACE INTO {chosen_collection} (id, string) VALUES
                ({random.randint(1, 1000000)}, '{given_string}')
                """
            )
            connection.commit()
        
    elif chosen_collection in ("RoastLevel", "Cafes"):
        collection = chosen_db[chosen_collection]
        given_string = input("Give text you want to input: ")
        collection.insert_one({"id": random.randint(1, 1000000), "string": given_string})
        
    elif chosen_collection in ("Users", "PaymentMethods"):
        given_string = input("Give text you want to input: ")
        cur.execute(
                f"""INSERT OR REPLACE INTO {chosen_collection} (id, string) VALUES
                ({random.randint(1, 1000000)}, '{given_string}')
                """
            )
        connection.commit()
        
def delete_database_data():
    chosen_db = client["CoffeeApp"]
    print("All collections in the database: [green]Beans, [green]BrewMethods, [green]Equipment, [green]RoastLevel, [green]Cafes, [green]Users, [green]PaymentMethods")
    chosen_collection = input("Enter the collection name to update data from: ")

    if chosen_collection in ("Beans", "BrewMethods", "Equipment"):
        collection = chosen_db[chosen_collection]
        print(f"\nAll documents in collection '{chosen_collection}':")
        for row in cur.execute(f"SELECT id, string FROM {chosen_collection}"):
            print(f"id: {row[0]}, string: {row[1]}")
        for instance in collection.find():
            print(f"id: {instance['id']}, string: {instance['string']}")
        chosen_id = int(input("Enter the id of the record/document you want to delete: "))
        collection.delete_one({"id": chosen_id})
        cur.execute(f"DELETE FROM {chosen_collection} WHERE id = ?", (chosen_id,))
        connection.commit()

    elif chosen_collection in ("RoastLevel", "Cafes"):
        collection = chosen_db[chosen_collection]
        print(f"\nAll documents in collection '{chosen_collection}':")
        for instance in collection.find():
            print(f"id: {instance['id']}, string: {instance['string']}")
        chosen_id = int(input("Enter the id of the record/document you want to delete: "))
        collection.delete_one({"id": chosen_id})

    elif chosen_collection in ("Users", "PaymentMethods"):
        print(f"\nAll records in table '{chosen_collection}':")
        for row in cur.execute(f"SELECT id, string FROM {chosen_collection}"):
            print(f"id: {row[0]}, string: {row[1]}")
        chosen_id = int(input("Enter the id of the record/document you want to delete: "))
        cur.execute(f"DELETE FROM {chosen_collection} WHERE id = ?", (chosen_id,))
        connection.commit()
    

if __name__ == "__main__":
    print("Connected to CoffeeDB successfully!\n")
    while True:
        print("\nPlease choose an option:")
        print("0: Exit\n1: Build Database (NOTE: This will erase existing data)\n2: Print Database Data\n3: Input Data\n4: Update Database\n5: Delete Database Data")
        input_number = input("Number and then enter: ")
        if input_number == "0":
            print("Thank You For Choosing CoffeeDB Database Access Program.")
            break
        elif input_number == "1":
            print("Are you sure you want to build the database? This will erase existing data. (y/n)")
            confirmation = input().lower()
            if confirmation == "y":
                print("Building Database...")
                initialize_databases()
            else:
                print("Build Database operation cancelled.")
        elif input_number == "2":
            print_database_data()
        elif input_number == "3":
            input_data_to_database()
        elif input_number == "4":
            update_database_data()
        elif input_number == "5":
            delete_database_data()
        else:
            print("Invalid choice. Please try again.")