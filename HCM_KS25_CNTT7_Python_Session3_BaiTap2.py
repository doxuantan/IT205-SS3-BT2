print('-- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT --')
for employee_number in range(1,4):
    print(f'ĐANG XỬ LÝ NHÂN VIÊN SỐ {employee_number}')
    working_days = int(input('Nhập số ngày công trong tháng: '))
    if working_days == 0: 
        print('Cảnh Báo: Nhân viên nghỉ cả tháng, không được duyệt thưởng!')
    else:
        bonus_amnount = working_days * 200000
        print(f'---> ĐÃ GỬI EMAIL: chúc mừng bạn nhận được {bonus_amnount} VNĐ tiền thưởng.')
        print('------------------------------------------\n')
print('Đã hoàn tất trình duyệt thưởng cho 3 nhân viên')