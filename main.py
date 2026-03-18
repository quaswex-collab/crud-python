with open("Residents.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    toot, name, fee = line.strip().split(",")

    Notice_name = f"Notice[{toot}].txt"

    with open(Notice_name, "w") as file:
        file.write(f"!Notice!\n")
        file.write(f"Payment request!\n\n")
        file.write(f"Apt_number: {toot}\n")
        file.write(f"Name: {name}\n")
        file.write(f"Fee: {fee}\n\n")
        file.write(f"Pay within 15 days.")

    print(f"{Notice_name} created!")