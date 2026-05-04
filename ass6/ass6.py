# CODE OPT

# INPUT
n = int(input("Enter number of statements: "))
code = []

print("\nEnter Three Address Code:\n")

for i in range(n):
    line = input()
    code.append(line)

optimized_code = []

# TABLES
expr_table = {}
copy_table = {}

# OPTIMIZATION
for line in code:
    line = line.strip()

    if "=" not in line:
        optimized_code.append(line)
        continue

    lhs, rhs = line.split("=")
    lhs = lhs.strip()
    rhs = rhs.strip()

    parts = rhs.split()

    # CONST FOLD
    if len(parts) == 3:
        op1, operator, op2 = parts

        if op1.isdigit() and op2.isdigit():
            result = eval(op1 + operator + op2)
            optimized_code.append(f"{lhs} = {result}")
            continue

        # ALG SIMP
        if operator == '+' and op2 == '0':
            optimized_code.append(f"{lhs} = {op1}")
            continue

        if operator == '*' and op2 == '1':
            optimized_code.append(f"{lhs} = {op1}")
            continue

        if operator == '*' and op2 == '0':
            optimized_code.append(f"{lhs} = 0")
            continue

        # COMMON EXPR
        expr = rhs

        if expr in expr_table:
            optimized_code.append(f"{lhs} = {expr_table[expr]}")
        else:
            expr_table[expr] = lhs
            optimized_code.append(line)

    # COPY PROP
    else:
        if rhs in copy_table:
            optimized_code.append(f"{lhs} = {copy_table[rhs]}")
        else:
            copy_table[lhs] = rhs
            optimized_code.append(line)

# OUTPUT
print("\n========= OPTIMIZED CODE =========\n")

for line in optimized_code:
    print(line)
    
    
# =========================================
# EXAMPLE INPUT 1
# Constant Folding
# =========================================

# 1
# t1 = 5 + 3


# =========================================
# EXAMPLE INPUT 2
# Common Subexpression Elimination
# =========================================

# 3
# t1 = a + b
# t2 = a + b
# t3 = a + b


# =========================================
# EXAMPLE INPUT 3
# Copy Propagation
# =========================================

# 3
# t1 = a
# t2 = t1
# x = t2


# =========================================
# EXAMPLE INPUT 4
# Algebraic Simplification
# =========================================

# 4
# t1 = a + 0
# t2 = b * 1
# t3 = c * 0
# t4 = 10 + 20


# =========================================
# EXAMPLE INPUT 5
# Mixed Optimization
# =========================================

# 5
# t1 = 5 + 3
# t2 = a + b
# t3 = a + b
# t4 = t2
# x = t4


# =========================================
# EXAMPLE INPUT 6
# Three Address Code
# =========================================

# 5
# t1 = b * c
# t2 = a - t1
# t3 = a - t1
# t4 = t2
# s = t4


# =========================================
# EXAMPLE INPUT 7
# More Optimization
# =========================================

# 6
# t1 = 2 + 2
# t2 = x + y
# t3 = x + y
# t4 = z * 1
# t5 = k * 0
# result = t3

#Remove-Item (Get-PSReadlineOption).HistorySavePath