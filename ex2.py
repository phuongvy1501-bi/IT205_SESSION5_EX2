# ==========================================
# (1) PHÂN TÍCH LỖI & TRACE CODE (LEGACY CODE):
# Lỗi: Biến tổng `total_students` bị đặt hoàn toàn bên ngoài vòng lặp, nên không được reset sau mỗi chi nhánh.
# Trace code cụ thể:
# - Chi nhánh 1: total_students = 0. Cộng các lớp (30+25+28) = 83 -> Hiển thị ĐÚNG 83.
# - Chi nhánh 2: total_students KHÔNG ĐƯỢC RESET, đang giữ giá trị 83 từ chi nhánh trước. 
#   Cộng thêm các lớp (20+22+18=60) -> Kết quả = 83 + 60 = 143 -> SAI (Cộng dồn sai).
# - Chi nhánh 3: total_students giữ nguyên 143. 
#   Cộng thêm các lớp (35+32+30=97) -> Kết quả = 143 + 97 = 240 -> SAI.
# 
# (2) CÁCH SỬA LỖI:
# - Chuyển dòng khởi tạo `total_students = 0` vào bên TRONG vòng lặp chi nhánh (vòng lặp ngoài).
# - Như vậy mỗi khi chuyển sang chi nhánh mới, biến tổng sẽ được tự động reset về 0.
# ==========================================

# Khai báo số lượng chi nhánh và số lớp mỗi chi nhánh
so_chi_nhanh = 3
so_lop = 3

print("--- HỆ THỐNG THỐNG KÊ HỌC VIÊN RIKKEI EDUCATION --- \n")

# Vòng lặp ngoài: Duyệt theo từng chi nhánh
for chi_nhanh in range(1, so_chi_nhanh + 1):
    
    # SỬA LỖI Ở ĐÂY: Reset tổng học viên về 0 mỗi khi bắt đầu chi nhánh mới
    total_students = 0 
    
    print(f"--- Dữ liệu Chi nhánh {chi_nhanh} ---")
    
    # Vòng lặp trong: Duyệt theo từng lớp của chi nhánh hiện tại
    for lop in range(1, so_lop + 1):
        so_hoc_vien = int(input(f"Nhập số học viên lớp {lop}: "))
        total_students += so_hoc_vien # Cộng dồn học viên vào tổng của chi nhánh
        
    # In ra kết quả đúng của chi nhánh đó sau khi đã cộng xong tất cả các lớp
    print(f"=> Tổng số học viên của Chi nhánh {chi_nhanh}: {total_students} học viên\n")