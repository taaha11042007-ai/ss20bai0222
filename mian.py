player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A"),
    ("Kiaya", 110, 2400)
]

def calculate_bonus(matches: int, mmr: int) -> float:
    return (matches * 10) + (int(mmr) * 0.5)

def process_rewards(records: list):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        player_name = record[0] if len(record) > 0 else "Ẩn danh"
        
        try:
            player_name = record[0]
            matches_played = record[1]
            mmr_score = record[2]
            
            bonus_rp = calculate_bonus(matches_played, mmr_score)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            print(f"{player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"{player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

process_rewards(player_records)