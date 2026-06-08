# 1. Sau khi chạy dòng lệnh express_orders.insert(0, "GE100-FAST"), danh sách thay đổi thế nào?
# "GE100-FAST" được chèn vào đầu danh sách, đẩy các phần tử cũ sang phải: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]

# 2. Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
#    express_orders[1] = "GE102-UPDATED"
# vì sau khi chèn "GE100-FAST" vào vị trí số 0, phần tử "GE101" bị đẩy xuống index 1.

# 3. Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
# nằm ở index 2.

# 4. Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
#    express_orders.pop(3)
# do danh sách đã bị dịch chỉ số sau lệnh chèn đầu. Tại thời điểm này, vị trí index 3 đang chứa "GE103-CANCEL", lệnh pop(3) vô tình lấy đúng phần tử này ra và xóa nó khỏi danh sách, nhưng mục tiêu của bài toán là muốn giữ lại danh sách các đơn chưa giao, còn đơn hủy thì xóa hẳn bằng remove(value).

# 5. Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
# express_orders.remove("GE103-CANCEL")

# 6. Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
# lấy phần tử cuối cùng trong danh sách.

# 7. Vì sao dòng sau lấy sai đơn hàng đang giao?
#    current_order = express_orders.pop()
# vì pop() không truyền index sẽ lấy đơn hàng ở cuối danh sách ("GE104"), trong khi nghiệp vụ yêu cầu lấy đơn đầu tiên để đi giao ("GE100-FAST").

# 8. Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
# cần viết: current_order = express_orders.pop(0)

# 9. Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
# Sửa chỉ số cập nhật đơn hàng: express_orders[2] = "GE102-UPDATED"
# Sửa lệnh xóa đơn hủy: express_orders.remove("GE103-CANCEL")
# Sửa lệnh lấy đơn đầu tiên đi giao: current_order = express_orders.pop(0)

# Sửa lỗii
# Khởi tạo danh sách đơn hàng ban đầu bên ngoài vòng lặp
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
current_order = "Chưa có đơn nào đang giao"

while True:
    print("+===========================================+")
    print("            HỆ THỐNG QUẢN LÝ GRAB EXPRESS            ")
    print("+===========================================+")
    print("1. Thêm đơn hàng mới và chèn đơn hỏa tốc")
    print("2. Sửa mã đơn hàng bị nhập sai")
    print("3. Xóa đơn hàng bị khách hủy")
    print("4. Bắt đầu đi giao đơn hàng đầu tiên")
    print("5. Thoát chương trình")
    print("+============================================+")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            express_orders.append("GE104")
            express_orders.insert(0, "GE100-FAST")
            
            print("Đã thêm đơn hàng mới và cập nhật đơn hỏa tốc!")
            print("Danh sách hiện tại:", express_orders)

        case "2":
            express_orders[2] = "GE102-UPDATED"
            print("Đã sửa mã đơn hàng nhập sai thành công!")
            print("Danh sách hiện tại:", express_orders)

        case "3":
            express_orders.remove("GE103-CANCEL")         
            print("Đã xóa đơn hàng hủy khỏi hệ thống!")
            print("Danh sách hiện tại:", express_orders)

        case "4":
            current_order = express_orders.pop(0)
            print("Danh sách đơn hàng còn lại:", express_orders)
            print("Đơn hàng đang giao:", current_order)
            
        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")