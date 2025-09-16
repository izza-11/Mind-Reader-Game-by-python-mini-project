import random
print("Let's play a mind reader game! ")
print("\nThink of any number below 30 (don't tell me!).")
input("Press Enter when you have your number...")
print("\nNow, double that number.")
input("Press Enter to continue...")
# Generate a random number to add instead of always same number
add_number = random.randint(1, 10)  # Chooses a random number between 1 and 10
print(f"\nNow, add {add_number} to the result.")
input("Press Enter to continue...")
print("\nNow, half the total number and give it to poor people. 🎁")
input("Press Enter to continue...")
print("\nFinally, subtract the original number you first thought of.")
input("Press Enter for the magical reveal...\n")
num=2
result = add_number / num
print(f"✨ Your final answer is {result}! Am I right? 😉")