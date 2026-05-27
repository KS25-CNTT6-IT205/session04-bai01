#Cho phép thu ngân ngăn nhập vào tổng số tiền ban đầu của hóa đơn ( số nguyên)
sum_price = int(input("Nhập vào tổng số tiền "))

# #Nếu hóa đơn từ 5000000 VNĐ trở lên : Giảm 10% trên tổng số tiền
if(sum_price >= 5000000):
    discount_price = sum_price * 0.1
    sum_price = sum_price *0.9 # sum_price *= 0.9
# Hóa đơn thanh toán
print("Số tiền sau khi được giảm giá là",sum_price)
print("Số tiền giảm giá",discount_price)


# Nếu hóa đơn dưới 5000000 VNĐ : Không được giảm giá ( Giảm 0%)


