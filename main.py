print("계산할 수를 입력하세요:")
number = int(input())
print(f"입력한 수는 {number}입니다.")
print("계산할 연산자를 입력하세요 (+, -, *, /):")
operator = input()
print(f"입력한 연산자는 {operator}입니다.")
print("계산할 두 번째 수를 입력하세요:")
second_number = int(input())
if operator == "+":
    result = number + second_number
elif operator == "-":
    result = number - second_number
elif operator == "*":
    result = number * second_number
elif operator == "/":
    if second_number == 0:
        print("0으로 나눌 수 없습니다.")
        exit()
    result = number / second_number
else:
    print("잘못된 연산자입니다.")
    exit()
print(f"결과: {result}") 