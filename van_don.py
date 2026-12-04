def clean(text):
    if text == "":
        return ""

    char = text[0].upper()
    if char == " " or char == "-":
        return clean(text[1:])

    return char + clean(text[1:])

def luhn_sum(digits, double=False):
    if digits == "":
        return 0

    number = int(digits[-1])
    if double:
        number *= 2
        if number > 9:
            number -= 9

    return number + luhn_sum(digits[:-1], not double)

def valid_format(code):
    code = clean(code)

    if len(code) != 12:
        return False

    if code[:2] != "JT":
        return False

    digits = code[2:]
    if not digits.isdigit():
        return False

    return True

def is_valid(code):
    code = clean(code)

    if not valid_format(code):
        return False

    digits = code[2:]

    return luhn_sum(digits, False) % 10 == 0

def check_digit(first_nine):
    if len(first_nine) != 9 or not first_nine.isdigit():
        return None

    total = luhn_sum(first_nine, True)
    return (10 - total % 10) % 10

def invalid_codes(codes):
    if len(codes) == 0:
        return []

    code = clean(codes[0])
    if not is_valid(code):
        return [code] + invalid_codes(codes[1:])

    return invalid_codes(codes[1:])
