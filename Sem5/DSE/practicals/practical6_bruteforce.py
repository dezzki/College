import itertools

target = input("Enter password (a-z only, max 4 chars): ")
charset = "abcdefghijklmnopqrstuvwxyz"
attempts = 0

found = None
for length in range(1, 5):
    for guess in itertools.product(charset, repeat=length):
        attempts += 1
        guess = "".join(guess)
        if guess == target:
            found = guess
            break
    if found:
        break

if found:
    print("Password cracked:", found)
    print("Attempts:", attempts)
else:
    print("Not found (password too long or has other characters)")