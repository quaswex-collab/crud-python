# while True:
#     user_id = input("write your id here: ")
#     first_name = input("whats your 1st name?: ")
#     last_name = input("whats your last name?: ")
#     email = input("whats your email?: ")
#     phone_num = input("whats your phone num?: ")


# with open("Store_users.txt", "a") as file:
#     file.write(f"{user_id}, {first_name}{last_name}, {email}, {phone_num}")
# print("User saved")

# more = input("Whats more data?: ")
# if more.lower() == "shutdown":
#     break
# while True:

while True:
    a = int(input("1.Show students\n2.Add students\n3.Update students\n4.Delete students\n5.Exit\nChoose!: "))
    if a == 1:
        with open("Store_users.txt", "r") as file:
            print(file.read())

    elif a == 2:
        user_id = input("ID: ")
        first_name = input("First name: ")
        last_name = input("Last name: ")
        email = input("Email: ")
        phone = input("Phone number: ")

        with open("Store_users.txt", "a") as file:
            file.write(f"{user_id},{first_name},{last_name},{email},{phone}\n")

        print("Added!")

    elif a == 3:
        old_id = input("Enter ID to update: ")

        new_id = input("New ID: ")
        new_first = input("New first name: ")
        new_last = input("New last name: ")
        new_email = input("New email: ")
        new_phone = input("New phone: ")

        with open("Store_users.txt", "r") as file:
            lines = file.readlines()

        with open("Store_users.txt", "w") as file:
            for line in lines:
                info = line.strip().split(",")

                if info[0] == old_id:
                    file.write(f"{new_id},{new_first},{new_last},{new_email},{new_phone}\n")
                else:
                    file.write(line)
        print("User updated!")

    elif a == 4:
        delete_id = input("Enter ID to delete: ")

        with open("Store_users.txt", "r") as file:
            lines = file.readlines()

        with open("Store_users.txt", "w") as file:
            for line in lines:
                info = line.strip().split(",")

                if info[0] != delete_id:
                    file.write(line)
        print("User deleted!")


    elif a == 5:
        print("Program closed.")
        break
