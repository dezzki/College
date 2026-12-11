import random

with open("words.txt", "r") as f:
    words = [w.strip() for w in f if w.strip()]

count = int(input("How many words? "))
password = "-".join(random.sample(words, count))
print("Generated password:", password)