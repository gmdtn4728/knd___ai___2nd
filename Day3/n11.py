# 작업자 정보를 입력받아 출입 허가/거부를 판정한다

name = input("이름: ").strip()
has_id = input("출입증? (y/n): ") == "y"
hour = int(input("시각 (0-23): "))

allowed = ["김안전", "이작업", "박관리"]
denial = ""

if name not in allowed:
    denial = "미등록"
elif not has_id:
    denial = "출입증 없음"
elif not (6 <= hour < 22):
    denial = "야간"

print("❌ " + denial if denial else "✅ 허가")
