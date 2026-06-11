bookings = [
    {'id': 'BK001',
     'name': 'Phòng Thảo Luận A',
     'department': 'Phòng Marketing',
     'start_time': 9,
     'end_time': 12,
     'total_time': 3,
     'classify': 'Tiêu chuẩn'},

     {'id': 'BK002',
     'name': 'Phòng Thảo Luận B',
     'department': 'Phòng Kế toán',
     'start_time': 15,
     'end_time': 20,
     'total_time': 5,
     'classify': 'Dài'}
]

def classify_time(total_time):
    if total_time > 6:
        return 'Quá tải'
    elif total_time >= 4:
        return 'Dài'
    elif total_time >= 2:
        return 'Tiêu chuẩn'
    else:
        return 'Ngắn'


while True:
    print("""
================== MENU ===================
1. Hiển thị danh sách lịch đặt
2. Đăng ký lịch đặt phòng mới
3. Cập nhật thông tin lịch hẹn
4. Hủy/Xóa lịch đặt phòng
5. Tìm kiếm lịch đặt phòng
6. Thống kê mật độ sử dụng
7. Thoát chương trình
===========================================""")

    choice = input('Nhập vào lựa chọn (1-7): ')
    if choice.isdigit():
        choice = int(choice)
    else:
        print('Lựa chọn không hợp lệ! Phải là số từ 1 - 7.')
        break

    match choice:
        case 1:
            if not bookings:
                print('Chưa có danh sách!')
            else:
                print('=' * 60)
                print(f"{'Mã BK':<5} | {'Tên phòng':<10} | {'Người đặt':<10} | {'Giờ bắt đầu':<5} | {'Giờ kết thúc':<5} | {'Thời lượng':<5} | {'Phân loại':<5}")
                for item in bookings:
                    print(f"{item.get('id'):<5} | {item.get('name'):<10} | {item.get('department'):<10} | {item.get('start_time'):<5} | {item.get('end_time'):<5} | {item.get('total_time'):<5} | {item.get('classify'):<5}")

        case 2:
            while True:
                flag = True
                new_id = input('Nhập mã BK: ').strip().upper()
                if new_id == '':
                    print('Mã phòng không được để trống!')
                    continue
                for item in bookings:
                    if new_id == item['id'].strip():
                        print('Mã phòng đã tồn tại!')
                        flag = False
                        
                if flag == False:
                    continue
                break

            while True:
                new_name = input('Nhập tên phòng: ').strip()
                if new_name == '':
                    print('Tên phòng không được để trống!')
                    continue
                break

            while True:
                new_department = input('Nhập người đặt: ').strip()
                if new_department == '':
                    print('Tên người đặt không được để trống!')
                    continue
                break

            while True:
                new_start_time = input('Nhập giờ bắt đầu: ').strip()
                if new_start_time.isdigit():
                    new_start_time = int(new_start_time)
                else:
                    print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                    continue

                if new_start_time > 24 or new_start_time < 0:
                    print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                    continue
                break

            while True:
                new_end_time = input('Nhập giờ kết thúc: ').strip()
                if new_end_time.isdigit():
                    new_end_time = int(new_end_time)
                else:
                    print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                    continue

                if new_end_time > 24 or new_end_time < 0:
                    print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                    continue

                if new_end_time < new_start_time:
                    print('Giờ kết thúc phải lớn hơn giờ bắt đầu!')
                    continue

                break
            
            new_total_time = new_end_time - new_start_time
            new_classify = classify_time(new_total_time)
            new_booking = {
                'id': new_id,
                'name': new_name,
                'department': new_department,
                'start_time': new_start_time,
                'end_time':new_end_time,
                'total_time': new_total_time,
                'classify': new_classify
                }
            bookings.append(new_booking)


        case 3:
            if not bookings:
                print('Chưa có danh sách!')
            else:
                found = False
                update_id = input('Nhập vào mã BK cần cập nhật: ').strip().upper()
                for item in bookings:
                    if update_id == item['id'].strip():
                        found = True
                        while True:
                            new_name = input('Nhập tên phòng: ').strip()
                            if new_name == '':
                                print('Tên phòng không được để trống!')
                                continue
                            break

                        while True:
                            new_start_time = input('Nhập giờ bắt đầu: ').strip()
                            if new_start_time.isdigit():
                                new_start_time = int(new_start_time)
                            else:
                                print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                                continue

                            if new_start_time > 24 or new_start_time < 0:
                                print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                                continue
                            break

                        while True:
                            new_end_time = input('Nhập giờ kết thúc: ').strip()
                            if new_end_time.isdigit():
                                new_end_time = int(new_end_time)
                            else:
                                print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                                continue

                            if new_end_time > 24 or new_end_time < 0:
                                print('Giờ bắt đầu phải là số nguyên nằm trong khoảng từ 0-24!')
                                continue

                            if new_end_time < new_start_time:
                                print('Giờ kết thúc phải lớn hơn giờ bắt đầu!')
                                continue

                            break

                        new_total_time = new_end_time - new_start_time
                        new_classify = classify_time(new_total_time)
                        item['name'] = new_name
                        item['start_time'] = new_start_time
                        item['end_time'] = new_end_time
                        item['classify'] = new_classify
                        print('Cập nhật thành công!')
                    
                if found == False:
                    print('Không tìm thấy mã BK!')

        case 4:
            if not bookings:
                print('Chưa có danh sách!')
            else:
                found = False
                delete_id = input('Nhập vào mã BK cần xóa: ').strip().upper()
                for item in bookings:
                    if delete_id == item['id'].strip():
                        found = True

                        while True:
                            conform = input('Bạn có chắc muốn hủy lịch đặt phòng này không?(Y/N): ').strip().upper()
                            if conform == 'Y':
                                bookings.remove(item)
                                print(f'Xóa thành công lịch đặt phòng mã {delete_id}!') 
                                break
                            elif conform == 'N':
                                print(f'Không hủy lịch đặt phòng {delete_id}')
                                break
                            else:
                                print('Lựa chọn không hợp lệ!')
                                continue  

                if found == False:
                    print(f'Không tìm thấy mã {delete_id}!')
        case 5:
            if not bookings:
                print('Chưa có danh sách!')
            else:
                found = False
                search_bk = input('Nhập vào mã BK hoặc tên tên phòng họp: ').strip().lower()
                for item in bookings:
                    if search_bk == item['id'].strip().lower() or search_bk == item['name'].strip().lower():
                        found = True
                        print(f'Tìm thấy BK {search_bk}')
                        print(f"{item.get('id'):<5} | {item.get('name'):<10} | {item.get('department'):<10} | {item.get('start_time'):<5} | {item.get('end_time'):<5} | {item.get('total_time'):<5} | {item.get('classify'):<5}")
                
                if found == False:
                    print(f'Không tìm thấy BK {search_bk}')
        case 6:
            if not bookings:
                print('Chưa có danh sách!')
            else:
                short_count = 0
                standard_count = 0
                long_count = 0
                overload_counting = 0

                for item in bookings:
                    if item['classify'].strip().lower() == 'ngắn':
                        short_count += 1
                    
                    if item['classify'].strip().lower() == 'tiêu chuẩn':
                        standard_count += 1
                    
                    if item['classify'].strip().lower() == 'dài':
                        long_count += 1

                    if item['classify'].strip().lower() == 'quá tải':
                        overload_counting += 1

                print('----------------- THỐNG KÊ -----------------')
                print(f"""
Số lượng lượt đặt thuộc nhóm ngắn: {short_count}
Số lượng lượt đặt thuộc nhóm tiêu chuẩn: {standard_count}
Số lượng lượt đặt thuộc nhóm dài: {long_count}
Số lượng lượt đặt thuộc nhóm quá tải: {overload_counting}""")
        case 7:
            print('Thoát chương trình!')
            break
        case _:
            print('Lựa chọn không hợp lệ!')
        