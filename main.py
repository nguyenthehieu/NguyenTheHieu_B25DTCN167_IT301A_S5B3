from van_don import (
    make_parcels,
    clean,
    valid_format,
    is_valid,
    check_digit,
    invalid_codes,
    receive
)

def check_waybill():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()

    if choice == "1":
        raw_code = input("Mã vận đơn: ")
        code = clean(raw_code)

        if not valid_format(code):
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
        elif is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")

    elif choice == "2":
        first_nine = input("9 chữ số đầu: ").strip()

        if len(first_nine) != 9 or not first_nine.isdigit():
            print("Lỗi: Vui lòng nhập đúng 9 chữ số")
            return

        digit = check_digit(first_nine)
        print(f"Mã đầy đủ: JT{first_nine}{digit}")

    else:
        print("Lựa chọn không hợp lệ.")

def add_parcel(parcels):
    raw_code = input("Mã vận đơn: ")
    code = clean(raw_code)

    if not valid_format(code):
        print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
        return

    if not is_valid(code):
        print("Mã vận đơn sai chữ số kiểm tra")
        return

    recipient = input("Tên người nhận: ").strip()
    result = receive(parcels, code, recipient)

    if result is not None:
        print(result)

def check_batch():
    raw_codes = input("Nhập các mã vận đơn: ")

    codes = raw_codes.split(",")
    wrong_codes = invalid_codes(codes)
    total = len(codes)
    valid = total - len(wrong_codes)

    print(f"Hợp lệ {valid}/{total} mã.")

    if len(wrong_codes) > 0:
        print("Mã sai: " + ", ".join(wrong_codes))

def show_parcels(parcels):
    if len(parcels) == 0:
        print("Chưa có đơn hàng nào.")
        return

    for parcel in parcels:
        print(parcel)

def main():
    parcels = make_parcels()

    while True:
        print("\n===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
        print("1. Kiểm tra mã vận đơn")
        print("2. Nhận đơn")
        print("3. Kiểm tra lô mã của đối tác")
        print("4. Xem đơn đã nhận")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_waybill()

        elif choice == "2":
            add_parcel(parcels)

        elif choice == "3":
            check_batch()

        elif choice == "4":
            show_parcels(parcels)

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()