order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("""
  ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
  1. Hiển thị danh sách đơn hàng
  2. Cập nhật danh sách đơn hàng
  3. Thống kê đơn hàng theo trạng thái
  4. Thoát chương trình
  ======================================================
    """)
    
    try:
        choice = int(input("Mời nhập vào lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 1:
            print("\n============= HIỂN THỊ DANH SÁCH ĐƠN HÀNG ============")
            if len(order_list) == 0:
                print('Danh sách hiện tại trống!!!')
            else:
                for item in range(len(order_list)):
                    print(f' {item+1}. {order_list[item]}')
                    
        case 2:
            while True:
                print('''
        ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
        1. Thêm đơn hàng mới
        2. Sửa đơn hàng theo vị trí
        3. Xóa đơn hàng theo vị trí
        4. Quay lại menu chính
        ========================================
                ''')
                try:
                    choice_case2 = int(input("Mời nhập vào lựa chọn: "))
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    continue

                match choice_case2:
                    case 1:
                        order_code = input("Mời nhập vào mã đơn hàng: ").strip().upper()
                        order_status = input("Mời nhập vào trạng thái: ").strip().upper()
                        
                        order = f"{order_code} - {order_status}"
                        order_list.append(order)
                        print(f"Thêm thành công: {order}")
                        
                    case 2:
                        try:
                            local_edit = int(input("Mời nhập vào vị trí đơn hàng cần sửa: "))
                            if 1 <= local_edit <= len(order_list):
                                order_code = input("Mời nhập vào mã đơn hàng mới: ").strip().upper()
                                order_status = input("Mời nhập vào trạng thái mới: ").strip().upper()
                                
                                order_list[local_edit - 1] = f"{order_code} - {order_status}"
                                print("Sửa thành công!")
                            else:
                                print('Không tồn tại đơn hàng ở vị trí này!!!')
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            
                    case 3:
                        try:
                            local_remo = int(input("Mời nhập vào vị trí đơn hàng cần xóa: "))
                            if 1 <= local_remo <= len(order_list):
                                remove_order = order_list.pop(local_remo - 1)
                                print(f'Xóa thành công đơn hàng: {remove_order}')
                            else:
                                print('Không tồn tại đơn hàng ở vị trí này!!!')
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            
                    case 4:
                        break 
                        
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case 3:
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            
            stats = {
                "PENDING": 0,
                "DELIVERING": 0,
                "COMPLETED": 0,
                "CANCELLED": 0
            }
            
            for order in order_list:
                parts = order.split(" - ")
                if len(parts) == 2:
                    status = parts[1].strip()
                    if status in stats:
                        stats[status] += 1
            
            print(f"PENDING: {stats['PENDING']}")
            print(f"DELIVERING: {stats['DELIVERING']}")
            print(f"COMPLETED: {stats['COMPLETED']}")
            print(f"CANCELLED: {stats['CANCELLED']}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        case 4:
            print('Thoát chương trình. Hẹn gặp lại!!!')
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")