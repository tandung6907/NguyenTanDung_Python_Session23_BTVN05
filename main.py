import sys
from data.players import player_records
from reports.dungeon_report import display_players, show_leaderboard, export_player_report
from utils import open_treasure_chest, buy_item, fight_monster


def show_menu():
    print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
    print(" 1. Hiển thị danh sách người chơi")
    print(" 2. Mở rương báu ngẫu nhiên")
    print(" 3. Mua vật phẩm trong cửa hàng")
    print(" 4. Chiến đấu với quái vật")
    print(" 5. Xem bảng xếp hạng người chơi")
    print(" 6. Thoát chương trình")
    print("====================================================")


def main():
    records = player_records

    while True:
        show_menu()
        choice = input(" Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_players(records)
        elif choice == "2":
            open_treasure_chest(records)
        elif choice == "3":
            buy_item(records)
        elif choice == "4":
            fight_monster(records)
        elif choice == "5":
            show_leaderboard(records)
        elif choice == "6":
            print("Cảm ơn bạn đã tham gia Rikkei Dungeon!")
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()
