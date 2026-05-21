total_amount = int(input("Nhập vào tổng số tiền ban đầu"))
discount_amount = 0
if total_amount >= 500000:
    discount_amount = total_amount * 0.1
    print("Hoa don du dieu kien giam gia")
else:
    print("Hoa don khong du dieu kien giam gia")  

find_total = total_amount - discount_amount


print("\n===== KẾT QUẢ THANH TOÁN =====")
print("Tổng tiền ban đầu:", total_amount, "VND")
print("Số tiền giảm giá:", discount_amount, "VND")
print("Số tiền khách phải trả:", find_total, "VND")