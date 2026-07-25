def precedence(op):
    if op in ('+', '-'):
        return 1
    elif op in ('*', '/'):
        return 2
    elif op == '^':
        return 3
    return 0


def infix_to_postfix(expression):
    stack = []
    postfix = []
    i = 0

    while i < len(expression):
        ch = expression[i]

        # Ignore spaces
        if ch == " ":
            i += 1
            continue

        # If digit, read the complete number
        if ch.isdigit():
            num = ""
            while i < len(expression) and expression[i].isdigit():
                num += expression[i]
                i += 1
            postfix.append(num)
            continue

        # Left parenthesis
        elif ch == '(':
            stack.append(ch)

        # Right parenthesis
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())
            stack.pop()

        # Operator
        else:
            while (stack and stack[-1] != '(' and
                   precedence(stack[-1]) >= precedence(ch)):
                postfix.append(stack.pop())
            stack.append(ch)

        i += 1

    # Pop remaining operators
    while stack:
        postfix.append(stack.pop())

    return " ".join(postfix)


# Driver Code
expression = input("Enter Infix Expression: ")
print("Postfix Expression:", infix_to_postfix(expression))