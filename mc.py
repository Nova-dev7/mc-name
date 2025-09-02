import itertools
import string
import requests
import time

print("Choose mode:")
print("1 - Check single username")
print("$ - Brute force combinations")
mode = input("Enter choice: ").strip()

if mode == "1":
    username = input("Enter Minecraft username: ")
    url = f"https://api.mojang.com/users/profiles/minecraft/{username}"
    response = requests.get(url)

    if response.status_code == 200:
        print(f"❌ Taken: {username}")
    else:
        print(f"✅ Available: {username}")

elif mode == "$":
    print("\nCharacter type options:")
    print("0 - Digits")
    print("a - Letters (A-Z, a-z)")
    print("_ - Underscore")
    print("% - Custom characters")
    types = input("Enter your choice(s): ")

    chars = ""
    if "0" in types:
        chars += string.digits
    if "a" in types:
        chars += string.ascii_letters
    if "_" in types:
        chars += "_"
    if "%" in types:
        custom_chars = input("Enter your custom characters: ")
        chars += custom_chars

    if not chars:
        print("❌ No character types selected!")
        input("Press Enter to exit...")
        exit()

    # Length of username
    length = int(input("Enter username length: "))

    # Show only taken or available?
    filter_choice = input("Show only (t)aken or only (a)vailable? ").lower()

    for combo in itertools.product(chars, repeat=length):
        username = "".join(combo)
        url = f"https://api.mojang.com/users/profiles/minecraft/{username}"
        response = requests.get(url)

        if response.status_code == 200:  # Taken
            if filter_choice == "t":
                print(f"❌ Taken: {username}")
        else:  # Available
            if filter_choice == "a":
                print(f"✅ Available: {username}")

        time.sleep(0.5)  # Delay to avoid rate limit

else:
    print("Invalid choice!")

input("\nPress Enter to exit...")
