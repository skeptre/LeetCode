class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        # Rule 1: length.
        long_enough = len(password) >= 8

        # Rules 2-5: start False, switch on when we SEE the thing.
        has_lower = False
        has_upper = False
        has_digit = False
        has_special = False

        for ch in password:
            if ch.islower():
                has_lower = True
            if ch.isupper():
                has_upper = True
            if ch.isdigit():
                has_digit = True
            if ch in "!@#$%^&*()-+":
                has_special = True

        # Rule 6: start True, switch off if we see a repeat.
        no_repeats = True
        for i in range(1, len(password)):
            if password[i] == password[i - 1]:
                no_repeats = False

        # One decision: strong only if EVERY rule is True.
        return long_enough and has_lower and has_upper and has_digit and has_special and no_repeats