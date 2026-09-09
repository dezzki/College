def encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    row = 0
    direction = 1

    for char in text:
        fence[row].append(char)
        row += direction
        if row == rails - 1 or row == 0:
            direction = -direction

    result = ""
    for r in range(rails):
        result += "".join(fence[r])
    return result

def decrypt(text, rails):
    pattern = []
    row = 0
    direction = 1

    for _ in range(len(text)):
        pattern.append(row)
        row += direction
        if row == rails - 1 or row == 0:
            direction = -direction

    counts = [pattern.count(r) for r in range(rails)]

    index = 0
    rows = []
    for c in counts:
        rows.append(list(text[index:index + c]))
        index += c

    result = ""
    for r in pattern:
        result += rows[r].pop(0)
    return result

message = input("Enter the message: ")
key = int(input("Enter the number of rails: "))

encrypted = encrypt(message, key)
decrypted = decrypt(encrypted, key)

print("Encrypted:", encrypted)
print("Decrypted:", decrypted)