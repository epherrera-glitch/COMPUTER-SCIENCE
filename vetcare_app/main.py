import sqlite3

connection = sqlite3.connect("database/vetCare.db")
cursor = connection.cursor()

# Create Owners table
cursor.execute("""
CREATE TABLE IF NOT EXISTS owners (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL
)
""")

# Create Pets table
cursor.execute("""
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    species TEXT NOT NULL,
    age INTEGER,
    owner_id INTEGER,
    FOREIGN KEY (owner_id) REFERENCES owners(id)
)
""")

connection.commit()

while True:
    choice = input(
        "\nPress O to create an Owner\n"
        "Press P to create a Pet\n"
        "Press LO to list all Owners\n"
        "Press LP to list all Pets\n"
        "Press any other key to exit\n"
        "Your choice: "
    ).upper()

    if choice == "O":
        name = input("Please provide the owner's name:\n")
        phone = input("Please provide the owner's phone:\n")

        data = [name, phone]

        cursor.execute(
            "INSERT INTO owners (name, phone) VALUES (?, ?)",
            data
        )

        connection.commit()
        print("Owner created successfully.")

    elif choice == "P":
        name = input("Please provide the pet's name:\n")
        species = input("Please provide the pet's species:\n")
        age = input("Please provide the pet's age:\n")
        owner_id = input("Please provide the owner's ID:\n")

        data = [name, species, age, owner_id]

        cursor.execute(
            "INSERT INTO pets (name, species, age, owner_id) VALUES (?, ?, ?, ?)",
            data
        )

        connection.commit()
        print("Pet created successfully.")

    elif choice == "LO":
        result = cursor.execute("SELECT * FROM owners")
        owners = result.fetchall()

        if len(owners) == 0:
            print("No owners found.")
        else:
            print("\nOwners:")
            for owner in owners:
                print(str(owner[0]) + " - " + owner[1] + " - " + owner[2])

    elif choice == "LP":
        result = cursor.execute("""
            SELECT pets.id, pets.name, pets.species, pets.age, owners.name
            FROM pets
            LEFT JOIN owners ON pets.owner_id = owners.id
        """)
        pets = result.fetchall()

        if len(pets) == 0:
            print("No pets found.")
        else:
            print("\nPets:")
            for pet in pets:
                print(
                    str(pet[0]) + " - " +
                    pet[1] + " - " +
                    pet[2] + " - " +
                    str(pet[3]) + " years old - Owner: " +
                    str(pet[4])
                )

    else:
        print("Goodbye.")
        break

connection.close()