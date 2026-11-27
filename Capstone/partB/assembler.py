
import re
import sys

SYMBOLS = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

for i in range(16):
    SYMBOLS[f"R{i}"] = i

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101",
    "!A": "0110001", "-D": "0001111", "-A": "0110011",
    "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010",
    "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000",
    "D|A": "0010101",

    "M": "1110000", "!M": "1110001",
    "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010",
    "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101"
}

DEST = {
    "": "000", "M": "001", "D": "010",
    "MD": "011", "A": "100", "AM": "101",
    "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010",
    "JGE": "011", "JLT": "100", "JNE": "101",
    "JLE": "110", "JMP": "111"
}


def is_valid_symbol(symbol):
    return bool(re.fullmatch(r"[A-Za-z_.$:][A-Za-z0-9_.$:]*", symbol))


def first_pass(lines):
    rom_address = 0
    instructions = []
    symbols = SYMBOLS.copy()
    errors = False

    for line_number, original_line in enumerate(lines, 1):

        line = original_line.split("//")[0].strip()

        if not line:
            continue

        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1].strip()

            if not is_valid_symbol(label):
                print(f"Line {line_number}: invalid label")
                errors = True
                continue

            if label in symbols:
                print(f"Line {line_number}: invalid or duplicate label")
                errors = True
                continue

            symbols[label] = rom_address
        else:
            instructions.append((line_number, line))
            rom_address += 1

    return instructions, symbols, errors


def second_pass(instructions, symbols):
    machine_code = []
    variable_address = 16
    errors = False

    for line_number, instruction in instructions:

        try:
            if instruction.startswith("@"):
                value = instruction[1:].strip()

                if not value:
                    raise ValueError("invalid instruction")

                if value.isdigit():
                    address = int(value)

                    if address > 32767:
                        raise ValueError("address out of range")

                elif is_valid_symbol(value):
                    if value not in symbols:
                        symbols[value] = variable_address
                        variable_address += 1

                    address = symbols[value]

                else:
                    raise ValueError("invalid instruction")

                binary = format(address, "016b")

            else:
                if instruction.count("=") > 1 or instruction.count(";") > 1:
                    raise ValueError("invalid instruction")

                if "=" in instruction:
                    dest, instruction = instruction.split("=")
                else:
                    dest = ""

                if ";" in instruction:
                    comp, jump = instruction.split(";")
                else:
                    comp = instruction
                    jump = ""

                dest = dest.strip()
                comp = comp.strip()
                jump = jump.strip()

                if dest not in DEST:
                    raise ValueError("invalid destination")

                if comp not in COMP:
                    raise ValueError("invalid computation")

                if jump not in JUMP:
                    raise ValueError("invalid jump")

                binary = "111" + COMP[comp] + DEST[dest] + JUMP[jump]

            machine_code.append(binary)

        except ValueError as error:
            print(f"Line {line_number}: {error}")
            errors = True

    return machine_code, errors


def assemble(input_file):
    try:
        with open(input_file, "r") as file:
            lines = file.readlines()

    except FileNotFoundError:
        print("Error: Input file not found.")
        return

    instructions, symbols, first_errors = first_pass(lines)

    machine_code, second_errors = second_pass(instructions, symbols)

    if first_errors or second_errors:
        print("Assembly failed. Please fix the errors.")
        return

    output_file = input_file.rsplit(".", 1)[0] + ".hack"

    with open(output_file, "w") as file:
        for code in machine_code:
            file.write(code + "\n")

    print("Assembly successful!")
    print("Output file:", output_file)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
    else:
        assemble(sys.argv[1])
