from .stack import Stack


def balanced_parentheses(parentheses: str) -> bool:
    """
    Check if parentheses are balanced using a stack.
    https://en.wikipedia.org/wiki/Parenthesis_(mathematics)

    >>> balanced_parentheses("([]{})")
    True
    >>> balanced_parentheses("[()]{}{[()()]()}")
    True
    >>> balanced_parentheses("[(])")
    False
    >>> balanced_parentheses("1+2*3-4")
    True
    >>> balanced_parentheses("")
    True
    """
    stack: Stack[str] = Stack[str]()
    bracket_pairs: dict[str, str] = {"(": ")", "[": "]", "{": "}"}

    for bracket in parentheses:
        # Push opening brackets onto stack
        if bracket in bracket_pairs:
            stack.push(bracket)
        # If closing bracket, check for match
        elif bracket in bracket_pairs.values():
            if stack.is_empty() or bracket_pairs[stack.pop()] != bracket:
                return False
        # Ignore all non-bracket characters
    return stack.is_empty()


if __name__ == "__main__":
    from doctest import testmod

    testmod()
    examples = ["((()))", "((())", "(()))"]
    print("Balanced parentheses demonstration:\n")
    for example in examples:
        not_str = "" if balanced_parentheses(example) else "not "
        print(f"{example} is {not_str}balanced")
