import random

MIN_NUMBER = 1
MAX_NUMBER = 100

answer = random.randint(MIN_NUMBER, MAX_NUMBER)
print(f"{MIN_NUMBER} から {MAX_NUMBER} までの数字を当ててください。")
attempts = 0

while True:
    try:
        guess = int(input("入力してください:"))
    except ValueError:
        print("整数を入力してください")
    except (KeyboardInterrupt, EOFError):
        print("数字あてゲームを終了します。")
        break
    else:
        if not MIN_NUMBER <= guess <= MAX_NUMBER:
            print(f"範囲外の数字です。{MIN_NUMBER} から {MAX_NUMBER} までの整数を入力してください。")
            continue
        attempts += 1
        if guess > answer:
            print("もっと小さい数字です")
        elif guess < answer:
            print("もっと大きい数字です")
        else:
            print(f"正解！ {attempts} 回で当てました")
            break


