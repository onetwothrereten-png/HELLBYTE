import os

os.makedirs("bin", exist_ok=True)
import sys
import os

# =================================
# HELLBYTE V1.0
# SYMBOL PROGRAMMING LANGUAGE
# =================================

ALPHABET = {
    "A": "@#%^",
    "B": ")&$@#",
    "C": ")*%$",
    "D": "!@#$",
    "E": "%^&*",
    "F": "}{\":",
    "G": "!#$%",
    "H": "@*&^",
    "I": "#)$%",
    "J": "^&@!",
    "K": "%*$#",
    "L": "&!@^",
    "M": ")(#%",
    "N": "!^$&",
    "O": "@%*#",
    "P": "#$&!",
    "Q": "^)!@",
    "R": "%#&$",
    "S": "!@*^",
    "T": "&$#%",
    "U": "*@!#",
    "V": "^%$&",
    "W": "#@!%",
    "X": "$^&*",
    "Y": "!)(@",
    "Z": "%&^#"
}

REVERSE = {v: k for k, v in ALPHABET.items()}

# =================================
# 28 SYMBOL COMMANDS
# =================================

COMMANDS = {
    "!@#$%^&*()}{\":?><!@#$%^&*()}{": "PRINT",
    "@#$%^&*()}{\":?><!@#$%^&*()}{:": "INPUT",
    "#$%^&*()}{\":?><!@#$%^&*()}{\":": "ENCODE",
    "$%^&*()}{\":?><!@#$%^&*()}{\":?": "DECODE",
    "%^&*()}{\":?><!@#$%^&*()}{\":?>": "IF",
    "^&*()}{\":?><!@#$%^&*()}{\":?><": "ELSE",
    "&*()}{\":?><!@#$%^&*()}{\":?><!": "LOOP",
    "*()}{\":?><!@#$%^&*()}{\":?><!@": "MATH",
    "()}{\":?><!@#$%^&*()}{\":?><!@#": "CLEAR",
    ")}{\":?><!@#$%^&*()}{\":?><!@#$": "EXIT"
    ' ?><:"}{)(*&^%$#@!?><:"}{)(*&$': "WORDGEN",
}
def encode(text):
    result = []

    for char in text.upper():
        if char in ALPHABET:
            result.append(ALPHABET[char])
        elif char == " ":
            result.append("/")
        else:
            result.append(char)

    return " ".join(result)

def decode(text):
    result = []

    for code in text.split():
        if code == "/":
            result.append(" ")
        else:
            result.append(REVERSE.get(code, "?"))

    return "".join(result)

def execute(line):
    command = line[:28]
    argument = line[28:].strip()

    name = COMMANDS.get(command)

    if name == "PRINT":
        print(decode(argument))

    elif name == "INPUT":
        answer = input("INPUT: ")
        print(encode(answer))

    elif name == "ENCODE":
        print(encode(argument))

    elif name == "DECODE":
        print(decode(argument))

    elif name == "CLEAR":
        os.system("cls")

    elif name == "EXIT":
        sys.exit()

    elif name in ("IF", "ELSE", "LOOP", "MATH"):
        print(name, "is reserved for a future implementation.")

    else:
        print("UNKNOWN HELLBYTE COMMAND")

print("==============================")
print("       HELLBYTE V1.0")
print("     SYMBOL LANGUAGE")
print("==============================")

while True:
    try:
        line = input("\nHELLBYTE> ")
        execute(line)
    except KeyboardInterrupt:
        print("\nHELLBYTE STOPPED")
        break
