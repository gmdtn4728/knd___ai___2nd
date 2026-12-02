# 시각과 헬멧, 점수로 작업 허가/거부를 판정한다

hour = int(input("시각 (0-24): "))
helmet = input("헬멧? (y/n): ") == "y"
risk = int(input("점수: "))

factor = 1.0 if 9 <= hour < 18 else 1.5
adjusted = risk * factor

if not helmet:
    print("거부: PPE")
elif adjusted >= 80:
    print(f"거부: {adjusted:.0f}")
else:
    print(f"허가 ({adjusted:.0f})")
