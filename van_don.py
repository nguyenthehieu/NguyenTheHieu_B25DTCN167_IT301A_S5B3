def make_parcels():
    return [
        {"code": "JT8402193752", "receiver": "Nguyen Van A"},
        {"code": "JT2604559019", "receiver": "Tran Thi B"},
        {"code": "JT1234567890", "receiver": "Le Van C"}
    ]

# Làm sạch mã vận đơn 
def clean(text):
    if text == "":
        return ""

    char = text[0]

    if char == " " or char == "-":
        return clean(text[1:])

    return char.upper() + clean(text[1:])

# Tính tổng Luhn 
def luhn_sum(digits, double_next):
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double_next:
        digit = digit * 2
        if digit > 9:
            digit -= 9

    return digit + luhn_sum(digits[:-1], not double_next)

# Kiểm tra định dạng mã vận đơn
def valid_format(code):
    if len(code) != 12:
        return False

    if code[:2] != "JT":
        return False

    return code[2:].isdigit()

# Kiểm tra mã vận đơn
def check_code(code):
    code = clean(code)

    if not valid_format(code):
        return False

    return luhn_sum(code[2:], False) % 10 == 0

# Tạo mã vận đơn từ 9 chữ số đầu
def create_code(digits):
    digits = clean(digits)

    if len(digits) != 9 or not digits.isdigit():
        return None

    total = luhn_sum(digits, True)
    check_digit = (10 - total % 10) % 10

    return "JT" + digits + str(check_digit)

# Nhận đơn hàng
def receive(parcels, code, receiver):
    code = clean(code)
    receiver = receiver.strip()

    if not valid_format(code):
        return "Lỗi: Mã vận đơn phải gồm JT và 10 chữ số"

    if not check_code(code):
        return "Mã vận đơn sai chữ số kiểm tra"

    if receiver == "":
        return "Lỗi: Người nhận không được để trống"

    if find_parcel(parcels, code):
        return "Lỗi: Mã vận đơn đã được nhận"

    parcels.append({"code": code, "receiver": receiver})
    return "Nhận đơn thành công"

# Tìm đơn hàng 
def find_parcel(parcels, code, index=0):
    if index >= len(parcels):
        return False

    if parcels[index]["code"] == code:
        return True

    return find_parcel(parcels, code, index + 1)

# Lọc các mã sai 
def invalid_codes(codes):
    if codes == []:
        return []

    first = clean(codes[0])

    if not check_code(first):
        return [first] + invalid_codes(codes[1:])

    return invalid_codes(codes[1:])