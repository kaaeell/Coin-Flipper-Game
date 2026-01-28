import random

print("Welcome to the Coin Flipper Game!\n")
print("How to play:")
print("1. You will choose how many times you want to flip the coin.")
print("2. The computer will flip the coin that many times and show each result.")
print("3. At the end, you'll see how many times Heads and Tails appeared.")
print("4. You can play as many rounds as you want!\n")

while True:
    while True:
        try:
            num_flips = int(input("How many times do you want to flip the coin? "))
            if num_flips <= 0:
                print("Please enter a number greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    results = {"Heads": 0, "Tails": 0}

    for i in range(1, num_flips + 1):
        flip = random.choice(["Heads", "Tails"])
        print(f"Flip {i}: {flip}")
        results[flip] += 1

    print("\nResults:")
    print(f"Heads: {results['Heads']}")
    print(f"Tails: {results['Tails']}\n")

    play_again = input("Do you want to flip again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("\nThanks for playing!")
        break
