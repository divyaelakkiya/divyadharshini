import re

def check_password_strength(password: str) -> str:
    # String manipulation
    length = len(password)
    score = 0  
    if length >= 8:  # length requirement
        score += 1
    if re.search(r"[a-z]", password):  
        score += 1
    if re.search(r"[A-Z]", password):  
        score += 1
    if re.search(r"[0-9]", password): 
        score += 1
    if re.search(r"[@$!%*?&#]", password):  
        score += 1
    if score <= 2:
        return "Weak Password – Add uppercase, numbers & special characters."
    elif score == 3 or score == 4:
        return "Moderate Password – Try to increase length & add more variety."
    else:
        return "Strong Password – Well balanced!"

password = input("Enter your password: ")
print(check_password_strength(password))
