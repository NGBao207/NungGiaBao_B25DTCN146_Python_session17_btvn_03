from itertools import combinations


teams_list = []
match_schedule = []


def input_teams():
    """
    Nhập danh sách đội tuyển.
    Chuẩn hóa tên đội và loại bỏ trùng lặp.
    """
    global teams_list

    print("\n--- NHẬP DANH SÁCH ---")

    data = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    teams = [team.strip().upper() for team in data.split(",") if team.strip()]

    teams_list = list(dict.fromkeys(teams))

    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")


def create_schedule():
    """
    Tạo lịch thi đấu vòng tròn một lượt.
    """
    global match_schedule

    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return

    matches = combinations(teams_list, 2)

    match_schedule = [f"{team1} vs {team2}" for team1, team2 in matches]

    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    for i, match in enumerate(match_schedule, start=1):
        print(f"{i}. {match}")

    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


def create_match_id():
    """
    Tạo Match ID tự động.
    """

    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    for i, match in enumerate(match_schedule, start=1):

        team1, team2 = match.split(" vs ")

        code1 = f"{team1[:3]:X<3}"
        code2 = f"{team2[:3]:X<3}"

        match_id = f"M{i:02d}-{code1}-{code2}"

        print(f"Trận {i} ({match}) -> ID: {match_id}")


def show_menu():
    """
    Hiển thị menu.
    """
    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu")
    print("3. Tạo mã trận đấu tự động")
    print("4. Đóng hệ thống")
    print("==============================================")


def main():
    """
    Chương trình chính.
    """

    while True:

        show_menu()

        choice = input("Chọn chức năng (1-4): ")

        match choice:

            case "1":
                input_teams()

            case "2":
                create_schedule()

            case "3":
                create_match_id()

            case "4":
                print("Đóng hệ thống. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()