def calculate(expression):
    stack = []
    num = 0
    sign = '+'

    for i in range(len(expression)):
        char = expression[i]

        if char.isdigit():
            num = num * 10 + int(char)

        if char in "+-*/" or i == len(expression) - 1:
            if sign == '+':
                stack.append(num)
            elif sign == '-':
                stack.append(-num)
            elif sign == '*':
                stack.append(stack.pop() * num)
            elif sign == '/':
                stack.append(int(stack.pop() / num))

            sign = char
            num = 0

    return sum(stack)


# тест
expr = input("Введите выражение (например 3+5*2): ")
result = calculate(expr)
print("Результат:", result)