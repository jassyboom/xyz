temp_count = 1
label_count = 1


# TEMP VAR
def new_temp():
    global temp_count
    temp = f"t{temp_count}"
    temp_count += 1
    return temp


# LABEL GEN
def new_label():
    global label_count
    label = f"L{label_count}"
    label_count += 1
    return label


# TOKENIZE
def tokenize(expr):
    tokens = []
    current = ""

    for ch in expr:
        if ch.isalnum():
            current += ch
        else:
            if current:
                tokens.append(current)
                current = ""
            if ch.strip():
                tokens.append(ch)

    if current:
        tokens.append(current)

    return tokens


# EXPR TAC
def expression_tac(expr):
    tokens = tokenize(expr)

    i = 0
    while i < len(tokens):
        if tokens[i] in ['*', '/']:
            left = tokens[i - 1]
            op = tokens[i]
            right = tokens[i + 1]

            temp = new_temp()
            print(f"{temp} = {left} {op} {right}")

            tokens[i - 1:i + 2] = [temp]
            i = 0
        else:
            i += 1

    i = 0
    while i < len(tokens):
        if tokens[i] in ['+', '-']:
            left = tokens[i - 1]
            op = tokens[i]
            right = tokens[i + 1]

            temp = new_temp()
            print(f"{temp} = {left} {op} {right}")

            tokens[i - 1:i + 2] = [temp]
            i = 0
        else:
            i += 1

    return tokens[0]


# ASSIGN TAC
def assignment_tac(statement):
    statement = statement.replace(" ", "")
    statement = statement.replace(";", "")

    lhs, rhs = statement.split("=", 1)
    result = expression_tac(rhs)

    print(f"{lhs} = {result}")


# COND TAC
def condition_tac(condition):
    operators = ['<=', '>=', '==', '<', '>']

    for op in operators:
        if op in condition:
            left, right = condition.split(op)
            temp = new_temp()
            print(f"{temp} = {left} {op} {right}")
            return temp

    return None


# IF TAC
def if_tac(statement):
    condition = statement[
        statement.find("(")+1:
        statement.find(")")
    ]

    body = statement[
        statement.find(")") + 1:
    ].strip()

    t = condition_tac(condition)

    L1 = new_label()
    L2 = new_label()

    print(f"if {t} goto {L1}")
    print(f"goto {L2}")
    print(f"{L1}:")

    assignment_tac(body)

    print(f"{L2}:")


# IF ELSE
def if_else_tac(statement):
    condition = statement[
        statement.find("(")+1:
        statement.find(")")
    ]

    remaining = statement[
        statement.find(")") + 1:
    ].strip()

    parts = remaining.split("else")

    if_part = parts[0].strip()
    else_part = parts[1].strip()

    t = condition_tac(condition)

    L1 = new_label()
    L2 = new_label()
    L3 = new_label()

    print(f"if {t} goto {L1}")
    print(f"goto {L2}")
    print(f"{L1}:")

    assignment_tac(if_part)

    print(f"goto {L3}")
    print(f"{L2}:")

    assignment_tac(else_part)

    print(f"{L3}:")


# WHILE TAC
def while_tac(statement):
    condition = statement[
        statement.find("(")+1:
        statement.find(")")
    ]

    body = statement[
        statement.find(")") + 1:
    ].strip()

    START = new_label()
    BODY = new_label()
    END = new_label()

    print(f"{START}:")

    t = condition_tac(condition)

    print(f"if {t} goto {BODY}")
    print(f"goto {END}")
    print(f"{BODY}:")

    assignment_tac(body)

    print(f"goto {START}")
    print(f"{END}:")


# FOR TAC
def for_tac(statement):
    inside = statement[
        statement.find("(")+1:
        statement.find(")")
    ]

    body = statement[
        statement.find(")") + 1:
    ].strip()

    init, condition, update = inside.split(";")

    assignment_tac(init)

    START = new_label()
    BODY = new_label()
    END = new_label()

    print(f"{START}:")

    t = condition_tac(condition)

    print(f"if {t} goto {BODY}")
    print(f"goto {END}")
    print(f"{BODY}:")

    assignment_tac(body)
    assignment_tac(update)

    print(f"goto {START}")
    print(f"{END}:")


# MAIN
statement = input("Enter Statement: ")

print("\n========= THREE ADDRESS CODE =========\n")

if statement.startswith("if") and "else" in statement:
    if_else_tac(statement)

elif statement.startswith("if"):
    if_tac(statement)

elif statement.startswith("while"):
    while_tac(statement)

elif statement.startswith("for"):
    for_tac(statement)

elif "=" in statement:
    assignment_tac(statement)

else:
    print("Invalid Statement")
    
#Remove-Item (Get-PSReadlineOption).HistorySavePath