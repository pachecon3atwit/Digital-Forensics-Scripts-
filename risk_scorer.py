import hashlib, csv, re
from collections import Counter

def score_password_strength(pw):
    score = 0
    if len(pw) >= 8:  score += 1
    if len(pw) >= 12: score += 1
    if len(pw) >= 16: score += 1
    if re.search(r'[A-Z]', pw): score += 1
    if re.search(r'[a-z]', pw): score += 1
    if re.search(r'\d', pw):    score += 1
    if re.search(r'[^A-Za-z0-9]', pw): score += 2

    blacklist = ["password","123456","qwerty","welcome","letmein","admin"]
    if pw.lower() in blacklist: score = 0

    if score == 0:   return "CRITICAL"
    elif score <= 2: return "HIGH"
    elif score <= 4: return "MEDIUM"
    elif score <= 6: return "LOW"
    else:            return "SAFE"

passwords = [
    ("Thor", "password"),
    ("Hulk", "123456"),
    ("IronMan", "welcome1"),
    ("CaptainAmerica", "Summer2023!"),
    ("Deadpool", "Tr0ub4dor&3"),
    ("Hawkeye", "password"),   # reuse
    ("BlackWidow", "qwerty123"),
    ("Daredevil", "X#9mK!vL2@pQ"),
]

md5_map = Counter()
results = []

for user, pw in passwords:
    h = hashlib.md5(pw.encode()).hexdigest()
    md5_map[h] += 1
    risk = score_password_strength(pw)
    results.append((user, pw, h, risk))

print(f"{'User':<10} {'Password':<20} {'Risk Level':<10} {'Reused?'}")
print("-" * 60)
for user, pw, h, risk in results:
    reused = "YES ⚠️" if md5_map[h] > 1 else "No"
    print(f"{user:<10} {pw:<20} {risk:<10} {reused}")

# Summary
risk_counts = Counter(r[3] for r in results)
print("\n--- Risk Summary ---")
for level in ["CRITICAL","HIGH","MEDIUM","LOW","SAFE"]:
    print(f"{level}: {risk_counts.get(level, 0)}")