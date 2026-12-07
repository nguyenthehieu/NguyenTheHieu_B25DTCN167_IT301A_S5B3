from van_don import *

# Kiểm tra hàm clean
print("Muc 1: Kiem tra clean")
assert clean("jt 8402-1937-52") == "JT8402193752"
assert clean("") == ""
print("OK")

# Kiểm tra Luhn
print("Muc 2: Kiem tra Luhn")
assert luhn_sum("8402193752", False) == 40
print("OK")

# Kiểm tra mã vận đơn
print("Muc 3: Kiem tra ma van don")
assert check_code("JT8402193752") == True
assert check_code("JT8402193753") == False
print("OK")

# Tạo mã vận đơn
print("Muc 4: Tao ma van don")
assert create_code("260455901") == "JT2604559019"
print("OK")

# Kiểm tra danh sách mã sai
print("Muc 5: Kiem tra ma sai")
codes = [
    "JT8402193752",
    "JT8402193753",
    "JT2604559019"
]
assert invalid_codes(codes) == ["JT8402193753"]
assert invalid_codes([]) == []
print("OK")

# Kiểm tra nhận đơn
print("Muc 6: Kiem tra nhan don")
parcels = make_parcels()

result = receive(parcels, "JT8402193753", "Nguyen Van D")
assert result == "Mã vận đơn sai chữ số kiểm tra"

result = receive(parcels, "JT1111111111", "")
assert "không được để trống" in result
print("OK")

# Kiểm tra chương trình chính
print("Muc 7: Kiem tra main.py")
print("Hay chay main.py va thu nhap du lieu sai, sau do chon 5 de thoat.")

print("\nDa hoan thanh cac muc kiem tra co the tu dong.")