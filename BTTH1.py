"""
a. Input / Output
Input

Người dùng nhập từ bàn phím:

Lựa chọn menu (1 → 5)
Mã sản phẩm (str)
Tên sản phẩm (str)
Số lượng (int)
Đơn giá (int hoặc float)
Output

Hệ thống hiển thị:

Danh sách sản phẩm trong giỏ hàng
Tổng số lượng sản phẩm
Tổng tiền
Thông báo thêm/cập nhật/xóa thành công
Thông báo lỗi khi dữ liệu không hợp lệ
b. Đề xuất giải pháp
Cấu trúc dữ liệu
    Sử dụng List lồng nhau

c. Thiết kế thuật toán (Pseudocode)
Lặp vô hạn:
    Hiển thị menu
    Nhập lựa chọn

    Nếu lựa chọn = 1:
        Hiển thị giỏ hàng
        Tính tổng

    Nếu lựa chọn = 2:
        Nhập thông tin sản phẩm
        Kiểm tra dữ liệu hợp lệ

        Nếu mã tồn tại:
            Cộng số lượng
        Ngược lại:
            Thêm mới

    Nếu lựa chọn = 3:
        Nhập mã sản phẩm
        Nhập số lượng mới

        Nếu tồn tại:
            Cập nhật
        Ngược lại:
            Báo lỗi

    Nếu lựa chọn = 4:
        Nhập mã sản phẩm

        Nếu tồn tại:
            Xóa
        Ngược lại:
            Báo lỗi

    Nếu lựa chọn = 5:
        Thoát chương trình

    Ngược lại:
        Báo lỗi menu
"""
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n===== SHOPEE CART MENU =====")
    print("1. Xem gio hang")
    print("2. Them san pham")
    print("3. Cap nhat so luong")
    print("4. Xoa san pham")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        total_quantity = 0
        total_price = 0

        print("\n===== CHI TIET GIO HANG =====")

        for item in cart_items:
            subtotal = item[2] * item[3]

            print("Ma:", item[0])
            print("Ten:", item[1])
            print("So luong:", item[2])
            print("Don gia:", item[3])
            print("Thanh tien:", subtotal)
            print("---------------------")

            total_quantity += item[2]
            total_price += subtotal

        print("Tong so luong:", total_quantity)
        print("Tong tien:", total_price)

    elif choice == "2":
        product_id = input("Nhap ma san pham: ")
        product_name = input("Nhap ten san pham: ")

        quantity = int(input("Nhap so luong: "))
        price = int(input("Nhap don gia: "))

        if quantity <= 0 or price < 0:
            print("Du lieu khong hop le.")

        else:
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print("Da cong don so luong.")
                    break

            if found == False:
                cart_items.append([product_id, product_name, quantity, price])
                print("Them san pham thanh cong.")

    elif choice == "3":
        product_id = input("Nhap ma san pham can cap nhat: ")
        new_quantity = int(input("Nhap so luong moi: "))

        if new_quantity <= 0:
            print("So luong khong hop le.")

        else:
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    found = True
                    print("Cap nhat thanh cong.")
                    break

            if found == False:
                print("Ma san pham khong ton tai.")

    elif choice == "4":
        product_id = input("Nhap ma san pham can xoa: ")

        found = False

        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                found = True
                print("Xoa san pham thanh cong.")
                break

        if found == False:
            print("Ma san pham khong ton tai.")

    elif choice == "5":
        print("Thoat chuong trinh.")
        break

    else:
        print("Lua chon khong hop le.")

