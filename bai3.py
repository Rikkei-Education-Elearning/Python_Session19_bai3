# ==========================================================
# PHÂN TÍCH BÀI TOÁN
# ==========================================================
# 1. Input
#    - Danh sách roster (List[Dict])
#    - Dữ liệu nhập từ menu:
#         + Mã tuyển thủ
#         + Tên tuyển thủ
#         + Vị trí
#         + Lương
#         + Trạng thái
#
# 2. Output
#    - Hiển thị đội hình
#    - Thêm tuyển thủ mới
#    - Cập nhật lương hoặc trạng thái
#    - Báo cáo quỹ lương
#    - Ghi log toàn bộ hoạt động
#
# 3. Refactoring Plan (Clean Code)
#    - Sử dụng snake_case cho tên biến và hàm.
#    - Mỗi hàm chỉ thực hiện một nhiệm vụ (Single Responsibility).
#    - Bổ sung docstring cho tất cả hàm.
#    - Tránh hard-code lặp lại.
#    - Tách logic tính lương thực nhận thành hàm riêng.
#
# 4. Logging Strategy
#    - File log: roster_app.log
#    - Format:
#      [Thời gian] - [Level] - [Message]
#
# 5. Hàm update_player_status(roster_list)
#
#    Input:
#       roster_list (list)
#
#    Output:
#       Cập nhật lương hoặc trạng thái tuyển thủ.
#
#    Exceptions:
#       - Không tìm thấy mã tuyển thủ.
#       - Lương không phải số.
#       - Lương <= 0.
#
#    Pseudocode:
#
#       Nhập player_id
#       Tìm tuyển thủ
#
#       Nếu không tìm thấy:
#           Thông báo lỗi
#           Ghi log WARNING
#           return
#
#       Hiển thị thông tin hiện tại
#
#       Chọn:
#           1. Cập nhật lương
#           2. Cập nhật trạng thái
#
#       Nếu cập nhật lương:
#           Nhập lương mới
#           Kiểm tra hợp lệ
#           Cập nhật
#           Ghi log INFO
#
#       Nếu cập nhật trạng thái:
#           Chọn Active hoặc Benched
#           Cập nhật
#           Ghi log INFO
#
# 6. Hàm calculate_actual_pay(player_dict)
#
#       Nếu status == "Benched":
#            nhận 50% lương
#
#       Ngược lại:
#            nhận 100% lương
#
# ==========================================================
# SOURCE CODE
# ==========================================================

import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def find_player_by_id(roster_list, player_id):
    """Tìm tuyển thủ theo mã."""
    for player in roster_list:
        if player.get("player_id", "").upper() == player_id:
            return player
    return None


def calculate_actual_pay(player_dict):
    """Tính lương thực nhận."""
    salary = player_dict["salary"]
    status = player_dict["status"]

    if status == "Benched":
        return salary * 0.5

    return salary


def display_roster(roster_list):
    """Hiển thị đội hình."""
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)

    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"

        name = player.get("name", "Unknown")

        if status == "Benched":
            name = f"{name} [DỰ BỊ]"

        print(
            f"{player.get('player_id', 'N/A'):<8} | "
            f"{name:<20} | "
            f"{player.get('role', 'N/A'):<15} | "
            f"{player.get('salary', 0):<12,.1f} | "
            f"{status}"
        )

    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    """Chiêu mộ tuyển thủ mới."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    if find_player_by_id(roster_list, player_id):
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(
            f"Failed to sign player - Duplicate player ID {player_id}"
        )
        return

    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()

    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))

            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue

            break

        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

    player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }

    roster_list.append(player)

    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(
        f"Signed new player {name} with salary {salary}"
    )


def update_player_status(roster_list):
    """Cập nhật lương hoặc trạng thái."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    player = find_player_by_id(roster_list, player_id)

    if not player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
        return

    print(f"\nTuyển thủ: {player['name']}")
    print(f"Vị trí: {player['role']}")
    print(f"Lương hiện tại: {player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {player['status']}")

    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái")

    choice = input(
        "Chọn chức năng cập nhật (1-2): "
    ).strip()

    if choice == "1":
        old_salary = player["salary"]

        while True:
            try:
                new_salary = float(
                    input("Nhập mức lương mới: ")
                )

                if new_salary <= 0:
                    print(
                        "Lương phải là số dương. Vui lòng nhập lại."
                    )
                    continue

                break

            except ValueError:
                print(
                    "Lương phải là số. Vui lòng nhập lại."
                )

        player["salary"] = new_salary

        print(
            f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}."
        )

        logging.info(
            f"Updated player {player_id} salary from {old_salary} to {new_salary}"
        )

    elif choice == "2":
        print("\n1. Active")
        print("2. Benched")

        status_choice = input(
            "Nhập lựa chọn trạng thái (1-2): "
        ).strip()

        old_status = player["status"]

        if status_choice == "1":
            player["status"] = "Active"
        elif status_choice == "2":
            player["status"] = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return

        print(
            f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}."
        )

        logging.info(
            f"Updated player {player_id} status from {old_status} to {player['status']}"
        )


def generate_payroll_report(roster_list):
    """Báo cáo quỹ lương."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total_payroll = 0

    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<15} | "
        f"{'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}"
    )

    print("-" * 80)

    try:
        for player in roster_list:
            actual_pay = calculate_actual_pay(player)

            total_payroll += actual_pay

            print(
                f"{player['player_id']:<8} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{player['salary']:<12,.1f} | "
                f"{actual_pay:,.1f}"
            )

    except KeyError as error:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        logging.error(
            f"Missing key while generating payroll report: {error}"
        )
        total_payroll = 0

    print("-" * 80)
    print(
        f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}"
    )

    logging.info(
        f"Generated monthly payroll report. Total: {total_payroll}"
    )


def main():
    """Hàm chính."""

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":
            logging.info("System shutdown.")
            print("Thoát hệ thống.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()