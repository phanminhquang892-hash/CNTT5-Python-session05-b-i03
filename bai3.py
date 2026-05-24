""" 
Input
Người dùng nhập:
Số lượng phòng học → int
Số hàng ghế của từng phòng → int
Số ghế trên mỗi hàng → int

Output

Hiển thị sơ đồ ghế bằng dấu =

B1: Nhập số lượng phòng

B2: Nếu số phòng <= 0
        -> báo lỗi
        -> kết thúc chương trình

B3: Lặp qua từng phòng

        Nhập số hàng
        Nhập số ghế

        Nếu hàng <=0 hoặc ghế <=0
                -> báo lỗi
                -> continue

        Nếu hàng >10 hoặc ghế >10
                -> báo lỗi
                -> break

"""

room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0 :
    print("Số lượng phòng học không hợp lệ! ")
    exit()
else :
     for i in range(1, room_count + 1):
         print(f"\n====== Phòng học {i}  ======")
         
         rows = int(input("Nhập số hàng ghế: "))
         seats = int(input("Nhập số ghế mỗi hàng: "))
         
         if rows <= 0 or seats <= 0:
             print("Số hàng hoặc số ghế không hợp lệ!")
             break
         
         if rows > 10 or seats > 10:
             print("Số hàng hoặc số ghế quá lớn!")
             break
         
         print("Sơ đồ ghế:")
         
         for i in range(rows):
             print(" = " * seats)
         