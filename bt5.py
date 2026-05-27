count_bill=0
total_values=0;
big_bill =0
while True:
    values= int(input(f"Nhập giá trị hóa đơn thứ {count_bill+1}: "))
    key_stop= input("có muốn tiếp tục ko (y/n)")
    count_bill += 1
    total_values += values
    if values > 100000:
        big_bill += 1
    if key_stop == "y":
        continue
    else:
        print("Bạn đã dừng nhập hóa đơn.")
        break

print("báo cáo doanh thu lacccc")
print(f"Số hóa đơn đã nhập: {count_bill}")
print(f"Số hóa đơn có giá trị trên 100.000: {big_bill}")
print(f"Tổng doanh thu: {total_values}")

