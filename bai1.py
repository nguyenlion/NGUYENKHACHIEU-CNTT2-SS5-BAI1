# duyệt theo cách này khiến báo cáo ko gom dữ liệu theo từng chi nhánh vì
# vòng lặp bên ngoài là theo tháng nên sẽ bị gom nhóm theo tháng
# Theo nghiệp vụ thì nên duyệt theo chi nhánh ở vong lặp ngoài và duyệt theo
# tháng ở vòng lặp trong

branch_count = int(input('Nhập số lượng chi nhánh: '))
month_count = 3

for branch in range (1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f'Nhập doanh thu chi nhánh{branch}, tháng {month}: '))
        print(f'Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng')

# for branch in range(1, branch_count + 1):
#     for month in range(1, month_count + 1):
#         print(f'Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng')