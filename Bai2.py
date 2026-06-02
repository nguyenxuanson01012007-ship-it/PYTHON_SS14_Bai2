"""
1.Biến toàn cục có thể được truy cập từ mọi nơi trong chương trình (bao gồm cả bên trong hàm nếu chỉ đọc giá trị của nó).
2.Python phát hiện total_points bên trong hàm là một biến cục bộ (local variable), nhưng biến này lại được sử dụng trước khi được gán giá trị.
3. Không
Chương trình chạy bình thường vì:
    Chỉ đọc giá trị
    Không có phép gán cho total_points
    Python sẽ tìm thấy biến toàn cục bên ngoài hàm

4 Cách sửa 1 : Sử dụng từ khóa: global(global total_points)
5 Cách sửa 2 :Một hàm tốt nên dùng lệnh: return để trả kết quả.
"""

# Tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(current_points, points_earned):
    print(f"Đã cộng thêm {points_earned} điểm.")
    return current_points + points_earned

# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(total_points, 50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)