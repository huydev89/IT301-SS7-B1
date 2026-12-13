from quay_thuoc import make_shelf, receive, sell


def show_menu():
    print("\n===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    ds = shelf.items()
    for i in range(len(ds)):
        t = ds[i]
        print(f"{i + 1}. {t[0]} | {t[1]} | {t[2]} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def main():
    shelf = make_shelf()
    while True:
        show_menu()
        c = input("Chọn chức năng (1-5): ").strip()
        if c == "1":
            show_shelf(shelf)
        elif c == "2":
            kq = receive(shelf, input("Mã thuốc: "), input("Tên thuốc: "), input("Số hộp: "))
            if type(kq) == str:
                print(f"Lỗi: {kq}")
            else:
                loai = kq[0]
                t = kq[1]
                if loai == "cộng":
                    print(f"Đã cộng thêm {t[0]}: còn {t[2]} hộp.")
                else:
                    print(f"Đã thêm mới {t[0]}: còn {t[2]} hộp.")
        elif c == "3":
            shelf.checks = 0
            idx = shelf.find(input("Mã thuốc: "))
            if idx is not None:
                t = shelf.get(idx)
                print(f"Vị trí {idx + 1}: {t[1]}, còn {t[2]} hộp (so sánh {shelf.checks} mã).")
            else:
                print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
        elif c == "4":
            kq = sell(shelf, input("Mã thuốc: "), input("Số hộp: "))
            if type(kq) == str:
                print(f"Lỗi: {kq}")
            else:
                print(f"Đã bán {kq[0]}: còn {kq[2]} hộp.")
        elif c == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
