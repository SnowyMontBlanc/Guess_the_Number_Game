import random

result_number = random.randint(1,5)
print("1 から 5 までの数字を当ててください。")
print("result_number:", result_number)
input_count = 0

while True:
    try:
        input_number = int(input("入力してください:"))
        input_count += 1
    except ValueError as e:
        print(f"変換エラー: {e}")
    else:
        if input_number == result_number:
            print(f"正解！ {input_count} 回で当てました")
            break

        if input_number > result_number:
            print("もっと小さい数字です")

        if input_number < result_number:
            print("もっと大きい数字です")

