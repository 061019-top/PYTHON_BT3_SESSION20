import logging

# 1. CẤU HÌNH LOGGING
logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 2. DỮ LIỆU KHỞI TẠO
matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

# 3. CÁC HÀM XỬ LÝ NGHIỆP VỤ (CLEAN CODE & EXCEPTION HANDLING)

def display_matches(match_list: list):
    """
    Hiển thị danh sách trận đấu và kết quả dưới dạng bảng.
    """
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return
        
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    
    for match in match_list:
        try:
            score_str = f"{match['score_a']}-{match['score_b']}"
            print(f"{match['match_id']:<10} | {match['team_a']:<15} | {match['team_b']:<15} | {score_str:<7} | {match['status']}")
        except KeyError as e:
            logging.error(f"Data corruption missing key: {e}")

def add_match(match_list: list):
    """
    Thêm một trận đấu mới vào hệ thống với các bước kiểm tra tính hợp lệ.
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    if not match_id:
        print("\nMã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return
        
    for match in match_list:
        if match["match_id"] == match_id:
            print(f"\nLỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return
            
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    
    if not team_a or not team_b:
        print("\nTên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return
        
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def get_valid_score(prompt_message: str) -> int:
    """
    Hàm phụ trợ: Ép người dùng nhập điểm số hợp lệ (số nguyên >= 0).
    Bẫy lỗi ValueError khi nhập sai định dạng.
    """
    while True:
        try:
            score = int(input(prompt_message).strip())
            if score < 0:
                print("\nĐiểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as e:
            print("\nĐiểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

def update_score(match_list: list):
    """
    Cập nhật tỷ số cho trận đấu và xử lý logic trạng thái Completed/Pending.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break
            
    if not target_match:
        print(f"\nKhông tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return
        
    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    score_a = get_valid_score("Nhập điểm Đội A: ")
    score_b = get_valid_score("Nhập điểm Đội B: ")
    
    # Xử lý Edge Case: Tỷ số 0-0
    if score_a == 0 and score_b == 0:
        confirm = input("\nTỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm == 'y':
            target_match["status"] = "Completed"
        else:
            target_match["status"] = "Pending"
    else:
        target_match["status"] = "Completed"
        
    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def determine_winner(match: dict) -> str:
    """
    Hàm phụ trợ: Xác định đội chiến thắng dựa trên dictionary dữ liệu trận đấu.
    """
    try:
        if match["status"] == "Pending":
            return "Not Started"
            
        if match["score_a"] > match["score_b"]:
            return match["team_a"]
        elif match["score_b"] > match["score_a"]:
            return match["team_b"]
        else:
            return "Draw"
    except KeyError as e:
        logging.error(f"Missing key during winner determination: {e}")
        return "Error"

def generate_report(match_list: list):
    """
    Tạo báo cáo thống kê các trận đấu đã hoàn thành và xác định đội thắng.
    Sử dụng try-except KeyError để bẫy lỗi thiếu trường dữ liệu.
    """
    logging.info("User generated tournament report.")
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    
    completed_count = 0
    for match in match_list:
        try:
            if match["status"] == "Completed":
                winner = determine_winner(match)
                print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
                completed_count += 1
        except KeyError as e:
            logging.error(f"Missing data key in match record: {e}")
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")

# 4. HÀM ĐIỀU HƯỚNG CHÍNH (MAIN ENTRY POINT)

def main():
    """Vòng lặp menu chính của chương trình."""
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_matches(matches)
        elif choice == '2':
            add_match(matches)
        elif choice == '3':
            update_score(matches)
        elif choice == '4':
            generate_report(matches)
        elif choice == '5':
            logging.info("System closed and program exited.")
            print("\nĐã thoát chương trình. Tạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
            logging.warning("Invalid menu choice selected")
