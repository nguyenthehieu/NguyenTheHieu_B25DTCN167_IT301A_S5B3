from van_don import (
    make_parcels,
    clean,
    check_code,
    create_code,
    receive,
    invalid_codes
)

def show_menu():
    print("\n===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")

# Kiểm tra mã
def check_menu():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ")

    if choice == "1":
        code = clean(input("Mã vận đơn: "))

        if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
        elif check_code(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")

    elif choice == "2":
        digits = input("9 chữ số đầu: ")
        result = create_code(digits)

        if result is None:
            print("Lỗi: Vui lòng nhập đúng 9 chữ số.")
        else:
            print(f"Mã đầy đủ: {result}")

    else:
        print("Lựa chọn không hợp lệ.")

# Nhận đơn
def receive_menu(parcels):
    code = input("Mã vận đơn: ")
    receiver = input("Người nhận: ")

    result = receive(parcels, code, receiver)
    print(result)

# Kiểm tra lô mã
def batch_check():
    text = input("Nhập các mã vận đơn (cách nhau bởi dấu phẩy): ")

    codes = text.split(",")
    codes = clean_batch(codes)

    invalid = invalid_codes(codes)
    total = len(codes)
    valid = total - len(invalid)

    print(f"Hợp lệ {valid}/{total} mã.")

    if invalid:
        print("Mã sai: " + ", ".join(invalid))

# Làm sạch danh sách mã 
def clean_batch(codes):
    if codes == []:
        return []

    return [clean(codes[0])] + clean_batch(codes[1:])

# Xem đơn đã nhận
def show_parcels(parcels):
    print("\n===== DANH SÁCH ĐƠN ĐÃ NHẬN =====")

    if not parcels:
        print("Chưa có đơn hàng.")
        return

    show_parcels_recursive(parcels)

def show_parcels_recursive(parcels, index=0):
    if index >= len(parcels):
        return

    parcel = parcels[index]

    print(f"Mã: {parcel['code']} - Người nhận: {parcel['receiver']}")
    show_parcels_recursive(parcels, index + 1)

def main():
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            check_menu()

        elif choice == "2":
            receive_menu(parcels)

        elif choice == "3":
            batch_check()

        elif choice == "4":
            show_parcels(parcels)

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()