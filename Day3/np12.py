# 위험 점수에 따라 메시지와 조치를 분기한다

score = int(input("위험 점수: "))

if score >= 90:
    grade = "매우위험"
    action = "작업 중지, 현장 대피"
elif score >= 70:
    grade = "위험"
    action = "관리자 즉시 확인"
elif score >= 50:
    grade = "주의"
    action = "감시 강화"
elif score >= 30:
    grade = "관심"
    action = "주기적 확인"
else:
    grade = "정상"
    action = "정상 운영"

print(f"{grade} ({score}점) - {action}")
