import operator
from datetime import datetime
from tabulate import tabulate


def get_status(hp):
    if hp <= 0:
        return "Đã gục ngã"
    elif hp < 50:
        return "Nguy hiểm"
    elif hp < 100:
        return "Ổn định"
    else:
        return "Sung sức"


def display_players(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")
    for i, player in enumerate(records, 1):
        status = get_status(player["hp"])
        print(
            f"{i}. Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: {status}"
        )
    print("------------------------------")


def show_leaderboard(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    sorted_records = sorted(
        records,
        key=operator.itemgetter("level", "gold", "hp"),
        reverse=True
    )

    print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
    rows = [
        [i, p["name"], p["level"], p["gold"], p["hp"]]
        for i, p in enumerate(sorted_records, 1)
    ]
    headers = ["Hạng", "Tên", "Level", "Gold", "HP"]
    print(tabulate(rows, headers=headers, tablefmt="simple"))
    print("--------------------------------")


def export_player_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[Báo cáo xuất lúc: {timestamp}]")

    rows = []
    for p in records:
        rows.append([
            p["player_id"],
            p["name"],
            p["hp"],
            p["mana"],
            p["gold"],
            p["level"],
            get_status(p["hp"]),
            ", ".join(p["inventory"]) if p["inventory"] else "(trống)"
        ])

    headers = ["ID", "Tên", "HP", "Mana", "Gold", "Level", "Trạng thái", "Túi đồ"]
    print(tabulate(rows, headers=headers, tablefmt="grid"))
