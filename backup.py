exponent = "**"
input = [4, '+', 5, '*', '(', 9, '*', 9, ')','*', '(', 9, '*', 0, '*', '(', 9, '*', 0, ')', ')']
parent = []
finalized = []
#want to iterate over an entire string and find every "("
while ")" in input:
    end = input.index(")")
    start = end - 1
    while input[start] != "(":
        start -= 1
    parent.append(input[start:end])
    input[start:end] = [[len(parent) - 1]]
print(parent)
print(input)
