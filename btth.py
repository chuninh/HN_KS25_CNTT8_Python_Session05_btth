
employees_quantity =int(input("nhập số lượng nhân viên :"))

for i in range (0,employees_quantity):
    employees_name = input("nhập tên nhân viên :")
    working_day = int(input("nhập số ngày làm :"))
    if working_day <0 or working_day >22 :
        print("dữ liệu ko hợp lệ ")
        continue 
    else: 

        if working_day ==0 :
            print("nhân viên nghỉ toàn tháng ")
        elif working_day >= 18:
            print(f"{employees_name}:{"*" * working_day}")
            print("làm việc chăm chỉ ")
        elif working_day<10:
            print(f"{employees_name}:{"*" * working_day}")
               
            print("làm việc ít ")
        else :
            print(f"{employees_name}:{"*" * working_day}")
            print("làm việc bình thường")