'-------ex1--------'
"""text="Visca Barca Visca Catalonya"
print(text[0:6])
print(text[5:])
print(text[::-1])
print(len(text))
print(text[18:])
print(text[6:18])
print(text[::2])

print(text.count("a"))
clean = text.lower().replace(" ","")
print(clean)"""
'---------ex2--------'
"""for i in range (1,31):
    if i%3 == 0 and i%5 == 0:
        print("FizzBuzz")
    elif i%3 == 0:
        print("Fizz")
    elif i%5 == 0:
        print("Buzz")
    else:
        print(i)"""


'---------ex3----------'
"""n=int(input("Score: "))

if n<0 or n>100:
    print("Score Rejected")

elif n>=90 :
    print("Grade A - Excelent")
elif n>=80 :
    print("Grade B - Very good")
elif n>=70 :
    print("Grade C - Good")
elif n>=60 :
    print("Grade D - Pass")
else:
    print("Grade F - Try again")"""
'-----------ex4---------'
"""
USERNAME="student"
PASSWORD="python123"

attempts = 0
while attempts < 3:
    my_username=input("Username: ")
    my_password=input("Password: ")
    if my_username == USERNAME and my_password==PASSWORD:
        print("Welcome!")
        break
    else:
        attempts = attempts + 1
        attempts_left=3-attempts
        print(f"Wrong creditentials {attempts_left}")



'------ex5--------'

sentence="Ana are mere"
words=sentence.split()

print(f"Numarul de caractere {len(sentence)}")
print(f"Numarul de cuvinte {len(words)}")


# 1. Palindrom
text = input("Text: ")
# Păstrăm doar literele mici și eliminăm spațiile/punctuația
clean_text = "".join(ch for ch in text.lower() if ch.isalnum())
is_palindrome = clean_text == clean_text[::-1]
print(f"Palindrome: {is_palindrome}")

# 2. Anagramă
word1 = input("First word: ")
word2 = input("Second word: ")

clean1 = "".join(ch for ch in word1.lower() if ch.isalnum())
clean2 = "".join(ch for ch in word2.lower() if ch.isalnum())

# Sortăm literele alfabetic și le comparăm
is_anagram = sorted(clean1) == sorted(clean2)
print(f"Anagram: {is_anagram}")

import random

# 1. Alegerea dificultății (Stretch Goal)
print("Welcome to the Number Guessing Game!")
difficulty = input("Choose difficulty (easy / normal / hard): ").strip().lower()

if difficulty == "easy":
    max_number = 50
    max_attempts = 8
elif difficulty == "hard":
    max_number = 200
    max_attempts = 6
else:
    # Setările implicite pentru 'normal' sau orice altceva tastează utilizatorul
    max_number = 100
    max_attempts = 7

# Generăm numărul secret în funcție de dificultatea aleasă
secret = random.randint(1, max_number)

attempts = 0
previous_guess = None  # Aici vom salva ultima încercare pentru a o compara cu noua încercare

# 2. Bucla principală a jocului
while attempts < max_attempts:
    raw_input = input(f"Guess the number (1-{max_number}): ").strip()

    # Validăm dacă utilizatorul a introdus un număr
    if not raw_input.isdigit():
        print("Please enter a valid whole number.")
        continue  # Sare înapoi la începutul buclei fără să consume o încercare

    guess = int(raw_input)

    # 3. Verificăm dacă a introdus același număr ca data trecută
    if guess == previous_guess:
        print("Warning: You just guessed that number! Try a different one.")
        continue  # Nu îi consumăm încercarea pentru greșeala asta

    # Dacă totul e ok, actualizăm ultima încercare și creștem contorul
    previous_guess = guess
    attempts += 1

    # 4. Logica de ghicire
    if guess == secret:
        print(f"Correct! You found it in {attempts} attempts.")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")

# 5. Blocul 'else' al buclei while
# Se execută DOAR dacă bucla s-a terminat normal (adică a atins numărul maxim de încercări fără să dea 'break')
if attempts == max_attempts and guess != secret:
    print(f"Game over! You've used all {max_attempts} attempts. The secret number was {secret}.")

"""