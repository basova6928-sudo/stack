from stack import Stack

def is_balanced(brackets):
    stack = Stack()
    matching_brackets = {')': '(', ']': '[', '}': '{'}
    opening_brackets = set(matching_brackets.values())

    for bracket in brackets:
        if bracket in opening_brackets:
            stack.push(bracket)
        elif bracket in matching_brackets:
            if stack.is_empty() or stack.peek() != matching_brackets[bracket]:
                return "Несбалансированно"
            stack.pop()

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"

if __name__ == "__main__":
    test_cases = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{}",
        "{{[(])]}}",
        "[[{())}]"
    ]

    for test in test_cases:
        result = is_balanced(test)
        print(f"'{test}' -> {result}")
