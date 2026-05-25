
# transaction.strip() không đổi chuỗi gốc? 
#    Do chuỗi (str) trong Python là bất biến [1]. Lệnh này trả về chuỗi mới chứ không sửa trên chuỗi cũ [1]. Muốn đổi phải gán ngược lại: transaction = transaction.strip().
# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
#    Là dấu sổ đứng |
# Vì sao split("-") sai? 
#    Vì dấu - chỉ nằm trong mã PYTHON-01 chứ không phải ký tự phân chia các cột dữ liệu.
# Dữ liệu bị lệch thế nào? 
#    Chuỗi bị bẻ đôi thành 2 phần tử thay vì 4 
# Vì sao cần .strip() lại sau khi tách?
#    Để xóa bỏ khoảng trắng thừa sát dấu | 
# Vì sao phải chuyển amount sang kiểu số? 
#    Vì chuỗi chữ không thể định dạng toán học. Chuyển sang số (int) mới có thể dùng f-string thêm dấu phẩy phân tách hàng nghìn (ví dụ: 15,000,000).


transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip()) 
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền: {amount:,} VND") 
print("Trạng thái:", status)
