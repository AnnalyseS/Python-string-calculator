#!/usr/bin/env python3

print(
" ______________________________________________________________________________________\n"
"|$  Welcome to my string parse calculator V.1.0!                                       |\n"\
"|$  At the moment it is not scientific but can handle order of operations              |\n"\
"|$  parentheses, exponents, multiplication, division, addition, subtraction            |\n"\
"|$  If you wish to convert to decimal, simply type 'decimal' into the command line.    |\n"\
"|$  Happy calculating!                                                                 |\n"\
"|______________________________________________________________________________________|")

def main():

    total = 0

    banned = "`~@#$%^&_}|:<>?=[]{;',"
    bad_pairs = ["++", "-+", "+*", "*+", "-*", "-/", "+/", "*/", "/+", "/*", "()", ")(", "***", "**/", "/**", "-**", "**+", "+**"]
    user_input = input("Calculate: ").strip().replace(" ", "").lower()
    operators = ["**", "+", "-", "/", "*"]

    while user_input != "quit":
        
        if user_input == "clear":
            total = 0
            print("calculator cleared!\ntotal: 0")
            user_input = input("Calculate: ").strip().replace(" ", "").lower()
            
        elif user_input == "":
            user_input = input("Calculate: ").strip().replace(" ", "").lower()

        elif not (user_input[len(user_input) - 1].isnumeric() or user_input.endswith(")")):
            print("Invalid calculation, please try again.")
            user_input = input("Calculate: ").strip().replace(" ", "").lower()

        else:
            p = 0
            for char in user_input:
                if char in banned:
                    p = 1

            q = 0
            for bad in bad_pairs:
                if bad in user_input:
                    q = 1

            if p == 1:
                print("Invalid calculation, please try again.")
                user_input = input("Calculate: ").strip().replace(" ", "").lower()

            elif q == 1:
                print("Invalid calculation, please try again.")
                user_input = input("Calculate: ").strip().replace(" ", "").lower()

            else:
                if not user_input[0] in operators:
                    total = calculation(user_input)
                else:
                    if user_input[0:2] == "**":
                        total **= calculation(user_input)
                    elif user_input[0] == "*":
                        total *= calculation(user_input)
                    elif user_input[0] == "/":
                        total //= calculation(user_input)
                    elif user_input[0] == "+":
                        total += calculation(user_input)
                    else:
                        total -= calculation(user_input)
            print(total)
            user_input = input().strip().replace(" ", "").lower()
            

    if user_input == "quit":
        print("Goodbye, thank you for using my calculator!")

def calculation(input):

    listed = parse(input)
    postfix = convert(listed)
    answer = calculate(postfix)
    input = answer
    return input

def calculate(input):

    evaluated = []
    for char in input:
        if str(char).isnumeric():
            evaluated.append(char)
        else:
            if len(evaluated) > 1:
                a = evaluated.pop(-1)
                b = evaluated.pop(-1)
                if char == "**":
                    evaluated.append(b ** a)
                elif char == "*":
                    evaluated.append(a * b)
                elif char == "/":
                    evaluated.append(b // a)
                elif char == "-":
                    evaluated.append(b - a)
                elif char == "+":
                    evaluated.append(a + b)
    final = evaluated.pop()
    input = final
    return input

def convert(input):

    precedence = {"+": 1, "-": 1, "*": 2, "/": 2, "**": 3}
    nums = []
    temp_ops = []

    for char in input:
        if str(char).isnumeric():
            nums.append(char)

        elif char == "(":
            temp_ops.append(char)

        elif char == ")":
            while temp_ops[-1] != "(":
                nums.append(temp_ops.pop())
            temp_ops.pop()

        else:
            while temp_ops and temp_ops[-1] != "(" and ((precedence[temp_ops[-1]] >
                precedence[char]) or (precedence[temp_ops[-1]] == precedence[char] and char != "**")):
                nums.append(temp_ops.pop())
            temp_ops.append(char)

    while temp_ops:
        nums.append(temp_ops.pop())
        
    input = nums
    return input

def parse(input):

    operation = []
    for char in input:
        operation.append(char)
    parsed = []
    total = ""
    i = 0
    while i < len(operation):
        if ("0" <= operation[i] <= "9"):
            total += operation[i]
            if i == len(operation) - 1:
                if len(total) > 0:
                    parsed.append(int(total))
        else:
            if len(total) > 0:
                parsed.append(int(total))
            parsed.append(operation[i])
            total = ""
        i += 1
    j = 0
    while j < len(parsed):
        if parsed[j] == "*" and parsed[j + 1] == "*":
            parsed[j] = "**"
            parsed.pop(j + 1)
        else:
            j += 1
    input = parsed
    return input

main()