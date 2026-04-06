incidents = {
    "Thor": "Account takeover - Jan 2024",
    "Hulk": "Brute-force login - Feb 2024",
    "Hawkeye": "Credential stuffing - Mar 2024",
}

for user, pw, h, risk in results:
    incident = incidents.get(user, "None")
    print(f"{user} | Risk: {risk} | Incident: {incident}")