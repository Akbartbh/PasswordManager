from crypto import generate_key, encrypt_password, decrypt_password
from storage import load_data, save_data
from utils import generate_password

def main():
    print("=== 🔐 Secure Password Manager ===")

    master_password = input("Enter master password: ")
    key = generate_key(master_password)

    data = load_data()

    while True:
        print("\n1. Add Password")
        print("2. View Password")
        print("3. Generate Password")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            site = input("Website: ")
            username = input("Username: ")
            password = input("Password: ")

            encrypted = encrypt_password(password, key)

            data[site] = {
                "username": username,
                "password": encrypted
            }

            save_data(data)
            print("✅ Saved securely!")

        elif choice == "2":
            site = input("Enter website: ")

            if site in data:
                encrypted = data[site]["password"]
                try:
                    decrypted = decrypt_password(encrypted, key)
                    print(f"Username: {data[site]['username']}")
                    print(f"Password: {decrypted}")
                except:
                    print("❌ Wrong master password!")
            else:
                print("No entry found.")

        elif choice == "3":
            print("Generated:", generate_password())

        elif choice == "4":
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()