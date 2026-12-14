from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")

        elif choice == "2":
            code_input = input("Mã bài: ")
            try:
                code = visit(reader, code_input)
                print(f"Đang đọc: {code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            try:
                code = go_back(reader)
                print(f"Đang đọc: {code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            try:
                code = go_forward(reader)
                print(f"Đang đọc: {code}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "5":
            print("1. Quay lại được  2. Tiến tới được")
            sub_choice = input("Chọn loại lịch sử: ").strip()
            if sub_choice == "1":
                items = history(reader, "back")
                print(", ".join(items) if items else "(trống)")
            elif sub_choice == "2":
                items = history(reader, "forward")
                print(", ".join(items) if items else "(trống)")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
