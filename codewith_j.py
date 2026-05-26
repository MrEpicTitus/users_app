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
    query = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        email TEXT UNIQUE
        )
    """
    try:
        with connection:
            connection.execute(query)
        print("Table was created succesfully!")
    except Exception as e:
        print(e)

# Step 3 - Add User to the database
def insert_user(connection, name:str, age:int, email:str):
    query = "INSERT INTO users (name, age, email) VALUES(?,?,?)"
    try:
        with connection:
            connection.execute(query, (name, age, email))
        print("User: {name} was added to your database!")
    except Exception as e:
        print(e)

# Step 4 - Querry all users in database
def fetch_users(connection, condition: str = None) -> list[tuple]:
    query = "SELECT * FROM users"
    if condition:
        query += f" WHERE {condition}"
    
    try: 
        with connection:
            rows = connection.execute(query).fetchall()
        return rows
    except Exception as e:
        print(e)
        
# Step 5 - Delete a user in database
def delete_user(connection, user_id:int):
    query = "DELETE FROM users WHERE id = ?"
    try:
        with connection:
            connection.execute(query, (user_id,))
        print(f"User ID: {user_id} has been deleted!")
    except Exception as e:
        print(e)

# Step 6 - Update an existing user
def update_user(connection, user_id:int, email:str):
    query = "UPDATE users SET email = ? WHERE id = ?"   #Paramaterized metrics: ?,?,...
    try:
        with connection:
            connection.execute(query,(email, user_id))
        print(f"User ID {user_id} has new email of {email}")
    except Exception as e:
        print(e)

# Bonus - Ability to add multiple users
def insert_users(connection, users:list[tuple[str, int, str]]):
    query = "INSERT INTO users (name, age, email) VALUES (?,?,?)"
    try:
        with connection:
            connection.executemany(query, users)
        print(f"{len(users)} users were added to the database!")
    except Exception as e:
        print(e)
        

# Main function wrapper

def main():
    connection = get_connection("subscribe.db")
    # Create my table
    try:
        create_table(connection)
        x = int(input("1 - activate, 2 - freeze: "))
        while x != 2:

            start = input("Enter Option (Add, Delete, Update, Search, Add Many):").lower()
            if start == "add":
                name = input("Enter name: ")
                age = int(input(" Enter age: "))
                email = input("Enter email: ")
                insert_user(connection, name, age, email)

            elif start == "search":
                print("All users:")
                for user in fetch_users(connection):
                    print(user)

            elif start == "delete":
                user_id = int(input("Insert user ID: "))
                delete_user(connection, user_id)

            elif start == "update":
                user_id = int(input("Insert uder ID: "))
                new_email = input("Insert new email: ")
                update_user(connection, user_id, new_email)

            elif start == "add many":
                users = [("Paganini", 45, "pagos@gmail.com"),
                        ("Wagner", 60, "mrwagner@outlook.com"), 
                        ("Choppin", 47, "jrchoppin@yahoo.com"), 
                        ("Stravinsky", 32, "stravos@gmail.com")]
                insert_users(connection, users)
            
            x = int(input("1 - activate, 2 - freeze: "))

            
    finally:
        connection.close()


if __name__=="__main__":
    main()

