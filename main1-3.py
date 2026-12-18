import random

random_number = random.randint(1, 100)

#print(random_number)

game_count = 1

while True:
    try:
        my_number = int(input("1~100 사이의 숫자를 입력하세요: "))

        if my_number < 1 or my_number > 100:
            print("범위를 벗어났습니다. 1~100 사이의 숫자를 입력하세요")
            continue

        if my_number > random_number:
            print("다운")
        elif my_number < random_number:
            print("업")
        elif my_number == random_number:
            print(f"축하합니다. {game_count}회 만에 맞췄습니다")
            break

        game_count = game_count + 1
    except ValueError:
        print("에러가 발생하였습니다. 숫자를 입력하세요")
    except (EOFError, KeyboardInterrupt):
        print("\n게임을 종료합니다.")
        break
