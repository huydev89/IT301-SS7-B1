class DrugArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        return self._size

    def capacity(self):
        return self._capacity

    def get(self, i):
        return self._data[i]

    def append(self, item):
        if self._size == self._capacity:
            self._capacity *= 2
            moi = [None] * self._capacity
            for i in range(self._size):
                moi[i] = self._data[i]
                self.copies += 1
            self._data = moi
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        target = code.strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == target:
                return i
        return None

    def items(self):
        return self._data[:self._size]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = 0
    shelf.checks = 0
    return shelf


def receive(shelf, code, name, qty_text):
    code = code.strip().upper()
    if len(code) != 5 or code[:2] != "LC" or not code[2:].isdigit():
        return "Mã thuốc phải có dạng LC và 3 chữ số"
    idx = shelf.find(code)
    if idx is None and name.strip() == "":
        return "Tên thuốc không được để trống"
    s = str(qty_text).strip()
    if not s.isdigit() or int(s) == 0:
        return "Số hộp phải là số nguyên dương"
    qty = int(s)
    if idx is not None:
        t = shelf.get(idx)
        t[2] += qty
        return "cộng", t
    t = [code, name.strip(), qty]
    shelf.append(t)
    return "thêm", t


def sell(shelf, code, qty_text):
    code = code.strip().upper()
    idx = shelf.find(code)
    if idx is None:
        return f"Không có thuốc {code}"
    s = str(qty_text).strip()
    if not s.isdigit() or int(s) == 0:
        return "Số hộp phải là số nguyên dương"
    qty = int(s)
    t = shelf.get(idx)
    if qty > t[2]:
        return f"Không đủ hàng: còn {t[2]} hộp"
    t[2] -= qty
    return t
