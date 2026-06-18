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


def calculate_actual_pay(player_dict):
    """
    Calculate actual salary.
    """

    if player_dict["status"] == "Benched":
        return player_dict["salary"] * 0.5

    return player_dict["salary"]


def display_roster(roster_list):
    """
    Display roster.
    """

    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print("ID       | Tên tuyển thủ        | Vị trí          | Lương        | Trạng thái")
    print("-" * 80)

    for player in roster_list:

        try:

            status = player.get(
                "status",
                "Unknown"
            )

            player_name = player["name"]

            if status == "Benched":
                player_name += " [DỰ BỊ]"

            print(
                f"{player['player_id']:<9}| "
                f"{player_name:<22}| "
                f"{player['role']:<15}| "
                f"{player['salary']:<13}| "
                f"{status}"
            )

        except KeyError as error:
            logging.error(
                "Missing key while displaying roster: %s",
                error
            )

    logging.info(
        "Coach viewed the team roster."
    )


def sign_player(roster_list):

    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    for player in roster_list:

        if player["player_id"] == player_id:

            print(
                "Lỗi: Mã tuyển thủ",
                player_id,
                "đã tồn tại."
            )

            logging.warning(
                "Failed to sign player - Duplicate player ID %s",
                player_id
            )

            return

    player_name = input(
        "Nhập tên tuyển thủ: "
    ).title()

    role = input(
        "Nhập vị trí thi đấu: "
    ).title()

    while True:

        try:

            salary = float(
                input(
                    "Nhập mức lương hàng tháng: "
                )
            )

            if salary <= 0:

                print(
                    "Lương phải là số dương. Vui lòng nhập lại."
                )

                continue

            break

        except ValueError:

            print(
                "Lương phải là số. Vui lòng nhập lại."
            )

            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

    roster_list.append(
        {
            "player_id": player_id,
            "name": player_name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )

    print(
        "Thành công: Đã chiêu mộ tuyển thủ",
        player_name
    )

    logging.info(
        "Signed new player %s with salary %s",
        player_name,
        salary
    )


def update_player_status(roster_list):

    print(
        "\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    for player in roster_list:

        if player["player_id"] == player_id:

            print("\nTuyển thủ:", player["name"])
            print("Vị trí:", player["role"])
            print("Lương hiện tại:", player["salary"])
            print("Trạng thái hiện tại:", player["status"])

            print("\n1. Cập nhật lương")
            print("2. Cập nhật trạng thái")

            choice = input(
                "Chọn chức năng cập nhật (1-2): "
            )

            if choice == "1":

                while True:

                    try:

                        new_salary = float(
                            input(
                                "Nhập mức lương mới: "
                            )
                        )

                        if new_salary <= 0:

                            print(
                                "Lương phải lớn hơn 0."
                            )

                            continue

                        old_salary = player["salary"]

                        player["salary"] = new_salary

                        logging.info(
                            "Updated player %s salary from %s to %s",
                            player_id,
                            old_salary,
                            new_salary
                        )

                        print(
                            "Thành công: Đã cập nhật lương."
                        )

                        break

                    except ValueError:
                        print(
                            "Lương phải là số."
                        )

            elif choice == "2":

                print("\n1. Active")
                print("2. Benched")

                status_choice = input(
                    "Nhập lựa chọn trạng thái (1-2): "
                )

                if status_choice == "1":
                    player["status"] = "Active"
                elif status_choice == "2":
                    player["status"] = "Benched"

                logging.info(
                    "Updated player %s status to %s",
                    player_id,
                    player["status"]
                )

                print(
                    "Thành công: Đã cập nhật trạng thái."
                )

            return

    print(
        "Không tìm thấy tuyển thủ mang mã",
        player_id
    )

    logging.warning(
        "Failed to update player - Player ID %s not found",
        player_id
    )


def generate_payroll_report(roster_list):

    print(
        "\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---"
    )

    if len(roster_list) == 0:

        print(
            "Đội hình hiện đang trống. Tổng quỹ lương: 0.0"
        )

        return

    total_payroll = 0

    print(
        "ID       | Tên tuyển thủ   | Trạng thái | Lương gốc    | Lương thực nhận"
    )

    print("-" * 80)

    for player in roster_list:

        try:

            actual_pay = calculate_actual_pay(
                player
            )

            total_payroll += actual_pay

            print(
                f"{player['player_id']:<9}| "
                f"{player['name']:<15}| "
                f"{player['status']:<11}| "
                f"{player['salary']:<13}| "
                f"{actual_pay}"
            )

        except KeyError as error:

            print(
                "Lỗi: Một tuyển thủ đang bị thiếu dữ liệu."
            )

            logging.error(
                "Missing key while generating payroll report: %s",
                error
            )

    print("-" * 80)

    print(
        "Tổng quỹ lương hàng tháng:",
        total_payroll
    )

    logging.info(
        "Generated monthly payroll report. Total: %s",
        total_payroll
    )


def main():

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":

            logging.info(
                "Roster management system closed."
            )

            print("Thoát hệ thống.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()
