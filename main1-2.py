import random

random_number = random.randint(1, 100)

#print(random_number)

game_count = 1

while True:
    # 숫자가 아닌 값을 넣으면 오류가 나요. 해결 방법은 main1-3.py에서 배워요.
    my_number = int(input("1~100 사이의 숫자를 입력하세요: "))

    if my_number > random_number:
        print("다운")
    elif my_number < random_number:
        print("업")
    elif my_number == random_number:
        print(f"축하합니다. {game_count}회 만에 맞췄습니다")
        break

    game_count = game_count + 1
