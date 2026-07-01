import re

class PasswordAnalyzer:
    @staticmethod
    def analyze(password: str) -> str:
        """
        Analyze password strength.
        Criteria:
        - Length >= 8
        - Uppercase
        - Lowercase
        - Numbers
        - Symbols
        """
        score = 0
        if not password:
            return "Weak"

        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
            
        if re.search(r"[A-Z]", password):
            score += 1
        if re.search(r"[a-z]", password):
            score += 1
        if re.search(r"[0-9]", password):
            score += 1
        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            score += 1

        if score <= 2:
            return "Weak"
        elif score <= 4:
            return "Medium"
        elif score <= 5:
            return "Strong"
        else:
            return "Very Strong"
