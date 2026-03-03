import re

def password_strength(v):
        if not re.search(r"[A-Z]", v):
            return "Password must contain uppercase letter"
        if not re.search(r"[a-z]", v):
            return "Password must contain lowercase letter"
        if not re.search(r"[0-9]", v):
            return "Password must contain digit"
        if not re.search(r"[!@#$%^&*()_+=\-]", v):
            return "Password must contain special character"
        return True
