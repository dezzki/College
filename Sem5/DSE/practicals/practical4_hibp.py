import hashlib
import urllib.request

def check_password_breached(password):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]
    url = "https://api.pwnedpasswords.com/range/" + prefix
    resp = urllib.request.urlopen(url, timeout=15)
    hashes = resp.read().decode().splitlines()
    for line in hashes:
        if line.split(":")[0] == suffix:
            return int(line.split(":")[1])
    return 0

with open("passwords.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        user, pwd = line.split(",")
        count = check_password_breached(pwd)
        if count > 0:
            print(user, "-> PASSWORD LEAKED", count, "times")
        else:
            print(user, "-> safe")