# PASS 1

class Symbol:
    def __init__(self, name, address=None):
        self.name = name
        self.address = address


class Literal:
    def __init__(self, value, address=None):
        self.value = value
        self.address = address


# OPCODE TABLE
MOT = {
    "START": ("AD", "01"),
    "END": ("AD", "02"),
    "ORIGIN": ("AD", "03"),
    "EQU": ("AD", "04"),
    "LTORG": ("AD", "05"),
    "DS": ("DL", "01"),
    "DC": ("DL", "02"),
    "ADD": ("IS", "01"),
    "MULT": ("IS", "03"),
    "LOAD": ("IS", "11"),
    "AD": ("IS", "01")
}


# SEARCH SYMBOL
def find_symbol(symtab, name):
    for i, sym in enumerate(symtab):
        if sym.name == name:
            return i
    return -1


# SEARCH LITERAL
def find_literal(littab, value):
    for i, lit in enumerate(littab):
        if lit.value == value:
            return i
    return -1


# PROCESS LITERAL POOL
def process_literals(littab, pooltab, lc):
    start = pooltab[-1]
    for i in range(start, len(littab)):
        if littab[i].address is None:
            littab[i].address = lc
            lc += 1
    pooltab.append(len(littab))
    return lc


# HANDLE INSTRUCTION
def handle_instruction(tokens, symtab, littab, pooltab, lc, ic):
    if tokens[0] not in MOT:
        if len(tokens) < 3:
            return lc

        label = tokens[0]
        index = find_symbol(symtab, label)

        if index == -1:
            symtab.append(Symbol(label, lc))
        else:
            symtab[index].address = lc

        opcode, operand = tokens[1], tokens[2]
    else:
        if len(tokens) < 2:
            return lc

        opcode, operand = tokens[0], tokens[1]

    if opcode not in MOT:
        return lc

    cls, op = MOT[opcode]
    code = f"({cls},{op})"

    # LITERAL
    if operand.startswith("="):
        create_new = False

        if len(pooltab) > 1:
            start = pooltab[-1]
            for i in range(start, len(littab)):
                if littab[i].value == operand:
                    create_new = True

        index = find_literal(littab, operand)

        if index == -1 or create_new:
            littab.append(Literal(operand))
            index = len(littab) - 1

        code += f" (L,{index + 1})"

    # SYMBOL
    else:
        index = find_symbol(symtab, operand)

        if index == -1:
            symtab.append(Symbol(operand))
            index = len(symtab) - 1

        code += f" (S,{index + 1})"

    ic.append(code)
    return lc + 1


# PASS 1 MAIN
def pass1(filename):
    symtab = []
    littab = []
    pooltab = [0]
    ic = []
    lc = 0

    with open(filename, "r") as file:
        lines = file.readlines()

    for line in lines:
        if ";" in line:
            line = line[:line.index(";")]

        line = line.strip()
        if not line:
            continue

        tokens = line.split()

        # START
        if tokens[0] == "START":
            lc = int(tokens[1])
            ic.append(f"(AD,01) (C,{tokens[1]})")

        # ORIGIN
        elif tokens[0] == "ORIGIN":
            expr = tokens[1]

            if "+" in expr:
                sym, val = expr.split("+")
                index = find_symbol(symtab, sym)

                if index != -1:
                    lc = symtab[index].address + int(val)

            ic.append("(AD,03)")

        # LTORG
        elif tokens[0] == "LTORG":
            ic.append("(AD,05)")
            lc = process_literals(littab, pooltab, lc)

        # END
        elif tokens[0] == "END":
            ic.append("(AD,02)")
            lc = process_literals(littab, pooltab, lc)
            break

        # IGNORE LITERAL
        elif tokens[0].startswith("="):
            continue

        # EQU
        elif len(tokens) >= 3 and tokens[1] == "EQU":
            sym1, sym2 = tokens[0], tokens[2]
            index = find_symbol(symtab, sym2)

            if index != -1:
                addr = symtab[index].address
                index1 = find_symbol(symtab, sym1)

                if index1 == -1:
                    symtab.append(Symbol(sym1, addr))
                else:
                    symtab[index1].address = addr

            ic.append(f"(AD,04) (S,{index + 1})")

        # DC
        elif len(tokens) >= 3 and tokens[1] == "DC":
            symbol = tokens[0]
            index = find_symbol(symtab, symbol)

            if index == -1:
                symtab.append(Symbol(symbol, lc))

            ic.append(f"(DL,02) (C,{tokens[2]})")
            lc += 1

        # DS
        elif len(tokens) >= 3 and tokens[1] == "DS":
            symbol = tokens[0]
            index = find_symbol(symtab, symbol)

            if index == -1:
                symtab.append(Symbol(symbol, lc))
            else:
                symtab[index].address = lc

            ic.append(f"(DL,01) (C,{tokens[2]})")
            lc += int(tokens[2])

        # INSTRUCTION
        else:
            lc = handle_instruction(tokens, symtab, littab, pooltab, lc, ic)

    # OUTPUT
    print("\n=== INTERMEDIATE CODE ===\n")
    for i, code in enumerate(ic):
        print(i + 1, code)

    print("\n=== SYMBOL TABLE ===\n")
    print("R#\tSymbol\tAddress")
    for i, s in enumerate(symtab):
        print(i + 1, "\t", s.name, "\t", s.address)

    print("\n=== LITERAL TABLE ===\n")
    print("R#\tLiteral\tAddress")
    for i, l in enumerate(littab):
        print(i + 1, "\t", l.value, "\t", l.address)

    print("\n=== POOL TABLE ===\n")
    print("R#\t#P\t#L")
    for i in range(len(pooltab) - 1):
        start = pooltab[i] + 1
        total = pooltab[i + 1] - pooltab[i]
        print(i + 1, "\t", start, "\t", total)


# MAIN
pass1(r"F:\lpcc_practical\ass1\sample.asm")

#Remove-Item (Get-PSReadlineOption).HistorySavePath