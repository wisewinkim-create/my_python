# 1. 숫자 입력받기 (input은 글자로 받으므로 int로 감싸서 숫자로 변환!)
num1 = int(input("첫 번째 숫자를 입력하세요: "))
num2 = int(input("두 번째 숫자를 입력하세요: "))

# 2. 계산하기
plus = num1 + num2
minus = num1 - num2
multiply = num1 * num2

# 3. 결과 출력하기
print("-" * 20)
print(f"더하기 결과: {plus}")
print(f"빼기 결과: {minus}")
print(f"곱하기 결과: {multiply}")
print("-" * 20)