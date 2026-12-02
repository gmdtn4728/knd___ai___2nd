# 이름, 시각, 출입증, 보호구, 점수로 출입을 판정한다

allowed = ["김안전", "이작업", "박관리"]

name = input("이름: ").strip()
hour = int(input("시각 (0-23): "))
has_id_card = input("출입증? (y/n): ") == "y"
helmet = input("헬멧? (y/n): ") == "y"
vest = input("조끼? (y/n): ") == "y"
risk_score = int(input("위험 점수: "))

denial = None

if name not in allowed:
    denial = "미등록"
elif not (6 <= hour < 22):
    denial = "야간 금지"
elif not has_id_card:
    denial = "출입증"
elif not (helmet and vest):
    denial = "PPE"
elif risk_score >= 80:
    denial = "고위험"

print("거부: " + denial if denial else "허가")
