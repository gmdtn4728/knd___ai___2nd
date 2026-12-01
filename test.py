# # print("=" * 40)
# # print("비전AI 스마트 안전관제 시스템")
# # print("=" * 40)
# # print("시스템 시작 준비 완료")
# # print("연결된 카메라: 4대")
# # print("등록된 작업자: 12명")
# # #안
# # """
# # ㅇㄴㅇㄴㅇㄴ
# # """
# # print('안전관제 시스템 시작')
# # print(2026)
# # worker_name = '김안전'
# # print(worker_name)

# # print("작업자: ", worker_name, "점수: ", 85)

# # #start_message.py

# # # start_message.py
# # print("=" * 50)
# # print("비전AI 스마트 안전관제 시스템")
# # print("=" * 50)
# # print("-" * 30)
# # print(" - 시스템 버전: v1.0")
# # print(" - 시작 시각: 2026-04-30 09:00:00")
# # print(" - 연결된 카메라: 4대")
# # print(" - 등록 작업자: 12명")
# # print()
# # print("시스템 가동 중...")

# # print("김안전", "이작업", "박관리", sep="!")
# # print("..........")

# # 1. CSV 형식
# print("CAM01", "위험감지", "2026-04-30 09:00:00", "85", sep=",")

# # worker_info.py
# worker_id = "W2026045"
# worker_name = "김안전"
# worker_age = 35
# risk_score = 25
# is_active = True

# print(worker_id, worker_name, sep=" | ")

# # 재할당
# risk_score = 80
# print("점수:", risk_score)

# four_types.py
# worker_count = 12 # int
# average_score = 72.5 # float
# worker_name = '김안전' # str
# is_helmet_on = True # bool

# # 연산 차이 확인
# print(worker_count + 1) # 13
# print(worker_name + " 작업자 ") # 김안전 작업자




# # input_to_number.py
# age_text = input("나이: ")
# print(age_text, type(age_text)) # str!

# age = int # 변환 후 계산
# age = int(age_text)
# print(age + 5) # 5년후

# # 점수 2개 입력 후 평균
# s1 = int(input("1차: "))
# s2 = int(input("2차"))
# print(f"평균: {(s1 + s2)/2}")



# score_processing.py
score = int(input("위험 점수 (0-100):"))

#백분율 등급 텍스트
percent = float(score)
grade = score // 20
risk_text = "점수: " + str(score)

# 두 작업자 점수 평균
s1 = int(input("작업자 1: "))
s2 = int(input("작업자 2: "))
print(f"평균: {(s1+s2)/2}, 최대: {max(s1,s2)}")