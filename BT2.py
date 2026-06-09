# Phân tích lỗi 
# Phép gán new_prescription = old_prescription không thể tạo ra một danh sách mới trong bộ nhớ . Nó chỉ là "nhãn" (tham chiếu) mới trỏ chung vào cùng một địa chỉ ô nhớ chứa danh sách gốc 
# Vì cả 2 biến đều nhìn về một thực thể duy nhất , bất kỳ hành động chỉnh sửa nào append(),pop() 

# Cách 1 : Phương thức copy(): new_list = old_list.copy()
# Cách 2 : Dùng kỹ thuật Slicing : new_list = old_list[:]
# Cách 3 : Dùng hàm dựng list(): new_list = list(old_list)
# Cách 4 : Dùng module copy áp dụng cho danh sách đa chiều : import copy ; new_list = copy.deecopy(old_list)

# new_prescription[0] là một string kiểu dữ liệu bất biến. Phương thức replace, khi được gọi sẽ xử lý và trả về một chuỗi mới đã thay thế từ ngữ , chứ bản thân nó không thể tự sửa đối giá trị tại vị trí index 0 của list hiện tại 

# Cú pháp cập nhật phần tử ở index 0 thành tên thuốc mới 
# new_prescription[0]= new_prescription[0].replace("Panadol","Pracetamol")

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]


def update_prescription(old_prescription):
   
    new_prescription = old_prescription.copy()
    
  
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
   
    
    return new_prescription
    

today_prescription = update_prescription(yesterday_prescription)


print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)