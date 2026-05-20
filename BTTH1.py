bill = float(input("Nhập tông tiền hóa đơn ban đầu: "))
if bill >= 500000 :
    discount = bill*0.1
    total_amount = bill - bill* 0.1
else :  
    total_amount = bill
    
print("----HÓA ĐƠN THANH TOÁN RIKKEI STORE----")
print(f"Số tiền được giảm giá : {discount} VND")
print(f"Tổng tiền khách phải trả : {total_amount} VND")