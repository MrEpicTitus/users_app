# All of our imports
import sqlite3


# Step 1 - Setup / Initialize Database
def get_connection(db_name):
    try:
        return sqlite3.connect(db_name)
    except Exception as e:
        print(f"Error:  {e}")
        raise


# Step 2 - Create a table in the database
def create_table(connection):
    querry = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT UNIQUE
        )
    """
    try:
        with connection:
            connection.execute(querry)
        print("Table was created succesfully!")
    except Exception as e:
        print(e)

# Step 3 - Add User to the database
def insert_user(connection, name:str, age:int, email:str):
    querry = "INSERT INTO users (name, age, email) VALUES(?,?,?)"
    try:
        with connection:
            connection.execute(querry, (name, age, email))
        print("User: {name} was added to your database!")
    except Exception as e:
        print(e)

# Step 4 - Querry all users in database

# Step 5 - Delete a user in database

# Step 6 - Update an existing user

# Bonus - Ability to add multiple users

# Main function wrapper

def main():
    connection = get_connection("subscribe.db")
    # Create my table
    try:
        create_table(connection)

        start = input("Enter Option (Add, Delete, Update, Search, Add Many):").lower()
        if start == "add":
            name = input("Enter name: ")
            age = int(input(" Enter age: "))
            email = input("Enter email: ")
            insert_user(connection, name, age, email)
    
    finally:
        connection.close()


if __name__=="__main__":
    main()

