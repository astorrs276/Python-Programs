import random
import base64
import json

# Testing
# random.seed(1)

# List of names of people playing
santas = ["malware", "grok", "monkey", "winter", "weather", "gravy"]

# List of people who do not want to give/receive gifts from other people
# Add to the list for each person that a giver does not want to give a gift to
# Make a new dictionary for each person
# Format:
# "gifter":["receiver1", "receiver2"]
restrictions = {
    "malware":["winter"],
    "winter":["malware"]
}

def print_choices():
    print("Choose an Option:\n" \
    "1. Decode a previous circle\n" \
    "2. Create a new circle")

def display_pairings(circle):
    display_order = circle.copy()
    random.shuffle(display_order)

    for gifter in display_order:
        receiver = circle[(circle.index(gifter) + 1) % len(circle)]
        # Clears terminal
        print("\033[H\033[2J", end="")

        print(f"The next gifter is {gifter}")
        input("Press Enter to reveal their target.")

        print(f"Your target is {receiver}")
        input("Press Enter to reveal the next gifter")

def assign_pairings():
    def backtrack(circle, remaining):
        # Checks if the circle is done
        if not remaining:
            # Returns cirle if valid
            if circle[0] not in restrictions.get(circle[-1], []):
                return circle
            return None

        # Randomizes the order of the remaining people
        candidates = remaining.copy()
        random.shuffle(candidates)

        # Iterates through until an acceptable pairing is found
        for name in candidates:
            if name in restrictions.get(circle[-1], []):
                continue

            # Tests the pairing recursively
            result = backtrack(circle + [name], [n for n in remaining if n != name])

            # Returns the circle if it was valid
            if result is not None:
                return result
        return None

    shuffled = santas.copy()
    random.shuffle(shuffled)

    # Tries all starting values in a random order
    for start in shuffled:
        remaining = [n for n in shuffled if n != start]

        result = backtrack([start], remaining)

        # Returns a valid circle or None if no circles are valid
        if result is not None:
            return result
    return None

# Converts the circle into json then encodes it in base64 so it can be checked later but not read immediately upon opening
def encode_circle(circle):
    pairings = {
        circle[i]:circle[(i + 1) % len(circle)]
        for i in range(len(circle))
    }

    circle_string = json.dumps(pairings)
    encrypted_circle = base64.b64encode(circle_string.encode("utf-8")).decode("utf-8")
    with open("santa_output.txt", "w", encoding="utf-8") as file:
        file.write(encrypted_circle)

# Decodes a previous circle and allows the user to get the target of any specified gifter
def decode_circle():
    circle = ""
    try:
        with open("santa_output.txt", "r", encoding="utf-8") as file:
            circle = base64.b64decode(file.read().strip().encode("utf-8")).decode("utf-8")
        pairings = json.loads(circle)

        while True:
            gifter = input("Enter the gifter you'd like the target of (q to quit): ").strip()
            if gifter == "q":
                break
            if gifter in pairings.keys():
                print(f"{gifter}'s target is {pairings[gifter]}")
            else:
                print("Invalid gifter")

    except FileNotFoundError:
        print("No previous circle was found at 'santa_output.txt'.")

    except (ValueError, UnicodeDecodeError):
        print("The saved circle is invalid or corrupted.")

# Creates a new circle
def new_circle():
    if len(santas) != len(set(santas)):
        print("There are duplicate names in the list of Santas.")
        return

    # Ensures there are no typos or invalid users in the restrictions
    valid = True
    for gifter, receivers in restrictions.items():
        if gifter not in santas:
            print(f"Unknown gifter in restrictions: {gifter}")
            valid = False

        for receiver in receivers:
            if receiver not in santas:
                print(f"Unknown receiver in restrictions: {receiver}")
                valid = False

    if not valid:
        return

    full_circle = assign_pairings()

    # Checks if it was possible to create a circle
    if full_circle is None:
        print("A circle is impossible with the current restrictions.")
        return

    display_pairings(full_circle)

    print("\033[H\033[2J", end="")
    print("Make sure to clear your terminal after this program finishes in order to fully hide the output")

    encode_circle(full_circle)

def main():
    while True:
        print_choices()
        choice = input(">> ")

        if choice == "1":
            decode_circle()
            break
        elif choice == "2":
            new_circle()
            break
        else:
            print("Invalid choice. Please choose again")

if __name__ == "__main__":
    main()
