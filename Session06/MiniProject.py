count_laptop = 0
count_phone = 0
count_tablet = 0



while True:
    print("---------MENU-------------")
    print("1.Xem báo cáo tồn kho")
    print("2.Nhập kho")
    print("3.Xuất kho")
    print("4.Cảnh báo hàng tồn kho thấp")
    print("5.Thoát chương trình")
    choice = int(input("Nhập lựa chọn của bạn: "))

    match choice:
        case 1:
            print("------ BÁO CÁO HÀNG TỒN KHO ---------")
            
            print(f"Laptop ({count_laptop}):")
            for i in range(1, count_laptop + 1):
                print("*", end = '')
            print()
            
            print(f"Phone ({count_phone}):")
            for i in range(1, count_phone + 1):
                print("*", end = '')
            print() 

            print(f"Tablet ({count_tablet}): ")
            for i in range(1, count_tablet + 1):
                print("*", end = '')
            print()
            

        case 2:
            while True:
                print("---- Danh sách đơn hàng ----")
                print("1. Laptop")
                print("2. Phone")
                print("3. Tablet")
                print("0. Thoát Nhập Kho...")
                choose = int(input("Bạn muốn NHẬP loại hàng nào: "))

                match choose:
                    case 1:
                        input_quantity_laptop = int(input("Nhập số lượng Laptop cần THÊM: "))
                        
                        if input_quantity_laptop < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Laptop):")
                            continue
                        
                        count_laptop += input_quantity_laptop
                        print("Đã thêm thành công (Laptop) vào trong kho!")
                    case 2:
                        input_quantity_phone = int(input("Nhập số lượng Phone cần THÊM: "))
                        
                        if input_quantity_phone < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Phone):")
                            continue

                        count_phone += input_quantity_phone
                        print("Đã thêm thành công (Phone) vào trong kho!")
                    case 3:
                        input_quantity_tablet = int(input("Nhập số lượng Tablet cần THÊM: "))
                        
                        if input_quantity_tablet < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Tablet):")
                            continue
                        
                        count_tablet += input_quantity_tablet
                        print("Đã thêm thành công (Tablet) vào trong kho!")
                    case 0: 
                        print("Đang thoát ra MENU...")
                        break
                    case _:
                        print("Nhập không hợp lệ! Vui lòng chọn loại hàng (1-3):")
                    
        case 3:
            while True:
                print("---- Danh sách đơn hàng ----")
                print("1. Laptop")
                print("2. Phone")
                print("3. Tablet")
                print("0. Thoát Xuất Kho...")
                choose = int(input("Bạn muốn XUẤT loại hàng nào: "))

                match choose:
                    case 1:
                        output_quantity_laptop = int(input("Nhập số lượng Laptop cần XUẤT: "))
                        
                        if output_quantity_laptop < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Laptop):")
                            continue

                        if output_quantity_laptop > count_laptop:
                            print("Không đủ hàng")
                        else:
                            count_laptop -= output_quantity_laptop
                            print("Đã XUẤT thành công (Laptop) vào trong kho!")
                    case 2:
                        output_quantity_phone = int(input("Nhập số lượng Phone cần XUẤT: "))
                        
                        if output_quantity_phone < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Phone):")
                            continue

                        if output_quantity_phone > count_phone:
                            print("Không đủ hàng")
                        else:
                            count_phone -= output_quantity_phone
                            print("Đã XUẤT thành công (Phone) vào trong kho!")
                    case 3:
                        output_quantity_tablet = int(input("Nhập số lượng Tablet cần XUẤT: "))
                            
                        if output_quantity_tablet < 0:
                            print("Số lượng nhập không hợp lệ! Vui lòng nhập lại (Tablet):")
                            continue

                        if output_quantity_tablet > count_tablet:
                            print("Không đủ hàng")
                        else:
                            count_tablet -= output_quantity_tablet
                            print("Đã XUẤT thành công (Tablet) vào trong kho!")
                    case 0: 
                        print("Đang thoát ra MENU...")
                        break
                    case _:
                        print("Nhập không hợp lệ! Vui lòng chọn loại hàng (1-3):")
        case 4:
            if count_laptop < 10:
                print(f"[CẢNH BÁO] Mặt hàng LAPTOP sắp hết (Chỉ còn {count_laptop} sản phẩm)!")

            if count_phone < 10:
                print(f"[CẢNH BÁO] Mặt hàng PHONE sắp hết (Chỉ còn {count_phone} sản phẩm)!")

            if count_tablet < 10:
                print(f"[CẢNH BÁO] Mặt hàng TABLET sắp hết (Chỉ còn {count_tablet} sản phẩm)!")
        case 5:
            print("Hệ thống đang đăng xuất...")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại...")
