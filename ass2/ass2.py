import re

file_path = r"F:\lpcc_practical\ass2\sample.asm"

MNT = []
MDT = []
intermediate_code = []
expanded_code = []

formal_parameter_table = {}
actual_parameter_table = []

mdt_index = 1

with open(file_path, 'r') as file:
    lines = file.readlines()


# PASS 1
i = 0
while i < len(lines):
    line = lines[i].strip()

    if line == "":
        i += 1
        continue

    if line.upper().startswith("MACRO"):
        parts = line.split(None, 1)

        if len(parts) > 1:
            header = parts[1]
        else:
            i += 1
            header = lines[i].strip()

        header_parts = header.split(None, 1)
        macro_name = header_parts[0]

        if len(header_parts) > 1:
            params = [p.strip() for p in header_parts[1].split(',')]
        else:
            params = []

        # ADD MNT
        MNT.append({
            "name": macro_name,
            "params": len(params),
            "start_index": mdt_index
        })

        formal_parameter_table[macro_name] = {
            f"#{idx+1}": param for idx, param in enumerate(params)
        }

        i += 1

        while i < len(lines) and lines[i].strip().upper() != "MEND":
            body_line = lines[i].strip()

            # PARAM REPLACE
            for idx, param in enumerate(params):
                body_line = re.sub(r'\b' + re.escape(param) + r'\b',
                                   f"#{idx+1}",
                                   body_line)

            MDT.append((mdt_index, body_line))
            mdt_index += 1
            i += 1

        MDT.append((mdt_index, "MEND"))
        mdt_index += 1

    else:
        intermediate_code.append(line)

    i += 1


# PASS 2
def get_macro(name):
    for entry in MNT:
        if entry["name"] == name:
            return entry
    return None


def expand_macro(name, actual_params):
    macro_entry = get_macro(name)
    if not macro_entry:
        return

    start = macro_entry["start_index"]

    param_map = {}
    for idx, val in enumerate(actual_params):
        param_map[f"#{idx+1}"] = val

    actual_parameter_table.append({
        "macro": name,
        "mapping": param_map
    })

    i = start - 1
    while MDT[i][1] != "MEND":
        line = MDT[i][1]

        # ARG REPLACE
        for key in param_map:
            line = line.replace(key, param_map[key])

        words = line.split()

        # NESTED MACRO
        if words and get_macro(words[0]):
            nested_name = words[0]
            nested_params = []
            if len(words) > 1:
                nested_params = [p.strip() for p in " ".join(words[1:]).split(',')]
            expand_macro(nested_name, nested_params)
        else:
            expanded_code.append(line)

        i += 1


for line in intermediate_code:
    words = line.split()

    if words and get_macro(words[0]):
        macro_name = words[0]
        actual_params = []
        if len(words) > 1:
            actual_params = [p.strip() for p in " ".join(words[1:]).split(',')]
        expand_macro(macro_name, actual_params)
    else:
        expanded_code.append(line)


# OUTPUT
print("\n===== INTERMEDIATE CODE =====")
for line in intermediate_code:
    print(line)

print("\n===== MNT TABLE =====")
print("{:<10} {:<10} {:<10}".format("Name", "Params", "StartIdx"))
for entry in MNT:
    print("{:<10} {:<10} {:<10}".format(
        entry["name"],
        entry["params"],
        entry["start_index"]
    ))

print("\n===== MDT TABLE =====")
print("{:<10} {}".format("Index", "Definition"))
for index, definition in MDT:
    print("{:<10} {}".format(index, definition))

print("\n===== FORMAL PARAM =====")
for macro in formal_parameter_table:
    print("\nMacro:", macro)
    for pos, formal in formal_parameter_table[macro].items():
        print(pos, "<->", formal)

print("\n===== ACTUAL PARAM =====")
for entry in actual_parameter_table:
    print("\nMacro:", entry["macro"])
    for pos, actual in entry["mapping"].items():
        print(pos, "<->", actual)

print("\n===== EXPANDED CODE =====")
for line in expanded_code:
    print(line)
    
#Remove-Item (Get-PSReadlineOption).HistorySavePath