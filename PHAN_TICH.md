PHÂN TÍCH VÀ THIẾT KẾ

1. Input / Output
- 1 (xem): in danh sách và số ô size/capacity, số lần chép.
- 2 (nhập): nhập mã, tên, số hộp -> mã có sẵn thì cộng dồn, mã mới thêm cuối; sai dữ liệu trả chuỗi lỗi.
- 3 (tìm): nhập mã -> in vị trí, số hộp và số lần so sánh.
- 4 (bán): nhập mã, số hộp -> trừ tồn; sai hoặc thiếu hàng trả chuỗi lỗi.
- Menu: chọn 1-5; sai nhập lại.

2. Luồng chương trình
Khởi tạo shelf = make_shelf(), lặp đọc lựa chọn 1-4 để gọi hàm tương ứng (chuỗi lỗi thì in Lỗi), chọn 5 thì thoát.

3. Mảng động từ 1 đến 9 thuốc
1: 1/1 (0) | 2: 2/2 (1) | 3: 3/4 (3) | 4: 4/4 (3) | 5..8: 5..8/8 (7) | 9: 9/16 (15).
Tổng số lần chép cho n thuốc nhỏ hơn 2n; phần lớn lần thêm ghi trực tiếp vào ô trống nên trung bình mỗi lần append là O(1).

4. Tìm theo mã và Big-O
- find: đầu = 1, cuối/không có = n; thời gian O(n).
- append: thường O(1), đầy phải chép O(n), trung bình O(1).
- items: O(n).
