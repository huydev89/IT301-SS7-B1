import main
from quay_thuoc import DrugArray, make_shelf, receive, sell

KEYS = ['1', '2', 'LC104', 'Men vi sinh Biolactyl', '30', '2', 'lc102', '', '10', '1', '3', 'lc103', '3', 'LC999', '4', 'LC101', '30', '4', 'LC101', '0', '2', 'LC10', 'X', '5', 'x', '5']


def check_append():
    a = DrugArray()
    caps = []
    expected = []
    for k in range(9):
        item = [f"LC{k:03d}", "Thuốc", 1]
        a.append(item)
        caps.append(a.capacity())
        expected.append(item)
    if caps != [1, 2, 4, 4, 8, 8, 8, 8, 16] or a.size() != 9 or a.copies != 15:
        return "sai capacity hoặc copies"
    if a.items() != expected:
        return "items sai"
    return None


def check_storage_rules():
    src = open("quay_thuoc.py", encoding="utf-8").read()
    if "_data.append" in src or "_data.insert" in src:
        return "không được dùng append/insert trên _data"
    a = DrugArray()
    for k in range(5):
        a.append([k])
    if len(a._data) != a.capacity() or a.capacity() != 8 or a.items() != [[0], [1], [2], [3], [4]]:
        return "vùng lưu trữ hoặc items sai"
    return None


def check_find():
    s = make_shelf()
    if s.find("LC101") != 0 or s.checks != 1:
        return "tìm mã đầu sai"
    s.checks = 0
    if s.find(" lc103 ") != 2 or s.checks != 3:
        return "tìm mã cuối sai"
    s.checks = 0
    if s.find("LC999") is not None or s.checks != 3:
        return "mã không có sai"
    return None


def check_receive_sell():
    s = make_shelf()
    if receive(s, "LC104", " Men vi sinh ", "30") != ("thêm", ["LC104", "Men vi sinh", 30]) or s.size() != 4:
        return "thêm mới sai"
    if receive(s, "lc102", "", "10") != ("cộng", ["LC102", "Berberin", 25]) or s.size() != 4:
        return "cộng dồn sai"
    if sell(s, "LC101", "24")[2] != 0:
        return "bán hết sai"
    if sell(s, "LC101", "1") != "Không đủ hàng: còn 0 hộp":
        return "lỗi hết hàng sai"
    if sell(s, "lc999", "1") != "Không có thuốc LC999":
        return "lỗi không có thuốc sai"
    if receive(s, "LC10", "X", "5") != "Mã thuốc phải có dạng LC và 3 chữ số":
        return "lỗi mã thuốc sai"
    if receive(s, "LC105", "X", "0") != "Số hộp phải là số nguyên dương":
        return "lỗi số hộp sai"
    if receive(s, "LC105", "  ", "5") != "Tên thuốc không được để trống":
        return "lỗi tên trống sai"
    return None


def check_many():
    a = DrugArray()
    for k in range(100000):
        a.append([k])
    if (a.copies, a.capacity()) != (131071, 131072):
        return f"ra {(a.copies, a.capacity())}"
    return None


def check_cli():
    inputs = KEYS[:]
    out = []

    def fake_input(prompt=""):
        return inputs.pop(0)

    def fake_print(s=""):
        out.append(str(s))

    main.input = fake_input
    main.print = fake_print
    main.main()

    text = "\n".join(out)
    lines = [
        "3. LC103 | Vitamin C 500mg | 40 hộp", "Đang lưu 3/4 ô, đã chép 0 lần", "Đã thêm mới LC104: còn 30 hộp.",
        "Đã cộng thêm LC102: còn 25 hộp.", "Đang lưu 4/4 ô, đã chép 0 lần", "Vị trí 3: Vitamin C 500mg, còn 40 hộp (so sánh 3 mã).",
        "Không có thuốc này (so sánh 4 mã).", "Lỗi: Không đủ hàng: còn 24 hộp", "Lỗi: Số hộp phải là số nguyên dương",
        "Lỗi: Mã thuốc phải có dạng LC và 3 chữ số", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã đóng quầy. Chúc sức khỏe!",
    ]
    pos = 0
    for line in lines:
        k = text.find(line, pos)
        if k < 0:
            return f'thiếu "{line}"'
        pos = k + len(line)
    return None


CHECKS = [
    ("append gấp đôi capacity, đếm copies", check_append),
    ("vùng lưu trữ có số ô cố định", check_storage_rules),
    ("tìm theo mã, đếm checks", check_find),
    ("nhập, bán thuốc và dữ liệu sai", check_receive_sell),
    ("100.000 lần append", check_many),
    ("chạy thử main.py với các thao tác mẫu", check_cli),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        err = check()
        if err is None:
            print("ĐẠT      |", name)
            passed += 1
        else:
            print("CHƯA ĐẠT |", name, "-", err)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
