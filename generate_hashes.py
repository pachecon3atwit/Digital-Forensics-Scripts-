import hashlib, bcrypt, csv

passwords = [
    ("Thor", "password"),                 # Very weak
    ("Hulk", "123456"),                   # Very weak
    ("IronMan", "welcome1"),              # Weak
    ("CaptainAmerica", "Summer2023!"),    # Moderate
    ("Deadpool", "Tr0ub4dor&3"),          # Strong
    ("Hawkeye", "password"),              # Reused (same as Thor)
    ("BlackWidow", "qwerty123"),          # Weak
    ("Daredevil", "X#9mK!vL2@pQ"),        # Very strong
]

with open("hashes.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["username", "md5", "sha1", "sha256", "bcrypt"])
    for user, pw in passwords:
        md5    = hashlib.md5(pw.encode()).hexdigest()
        sha1   = hashlib.sha1(pw.encode()).hexdigest()
        sha256 = hashlib.sha256(pw.encode()).hexdigest()
        bc     = bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()
        writer.writerow([user, md5, sha1, sha256, bc])

print("hashes.csv generated.")