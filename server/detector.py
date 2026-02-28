def detect_bruteforce(data):
    suspicious_keywords = [
        "admin",
        "root",
        "password",
        "login",
        "123456"
    ]

    data = data.lower()

    for word in suspicious_keywords:
        if word in data:
            return True

    return False