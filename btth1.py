inventory_stock = 100 
total_revenue = 0.0

menu ='''
 ========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
'''

def add_stock(amount):
    global inventory_stock
    print(f"Đã nhập thành công {amont} sản phẩm")
    inventory_stock += amount
    print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity,price):
    global inventory_stock, total_revenue
    discount = 0

    total_temp = quantity * price

    if total_temp >= 1000:
        discount = total_temp * 0.1
        vat = (total_temp - discount )* 0.08
    final_total = total_temp - discount + vat

    inventory_stock -= quantity
    total_revenue += final_total  
    

try: 
    while True:
        print(3/0)
        select = int(input("Chọn chức năng :"))

        if select == 1:
            print("Nhập thêm hàng vào kho")
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
            add_stock(amount)
        elif select == 2:
            print("Bán hàng (tính hóa đơn)")
            quantity = int(input("Nhập số lượng mua: "))
            price = int(input("Nhập đơn giá: "))
            if process_sale(quantity) == 0 :
                calculate_final_price(quantity, price)
        elif select == 3:
            print("Xem báo cáo tổng quan")
        elif select ==4 :
            print("Thoát chương trình thành công !")
            break
        else:
            print ("Vui lòng chọn đúng chứng năng từ 1-4 ")
except ValueError:
    print("Bạn cần nhập số! Yêu cầu nhập lại!")

