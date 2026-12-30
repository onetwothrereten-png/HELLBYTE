# HELLBYTE
### The Esoteric Programming Language

PUT YOUR SAVED CODE IN THE BIN FOLDER

HELLBYTE is a symbol-based programming language designed to be difficult, unusual, and challenging to read.

## 1. Requirements

- Windows 10 or Windows 11
- Python installed
- `hellbyte.py` — the HELLBYTE interpreter

## 2. Starting HELLBYTE

1. Open your HELLBYTE project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python hellbyte.py
```

To run a HELLBYTE file:

```bash
python hellbyte.py program.hell
```

## 3. HELLBYTE Symbol Alphabet

Each letter from A to Z has its own symbol code.

| Letter | Symbol code |
|---|---|
| A | `@#%^` |
| B | `)&$@#` |
| C | `)*%$` |
| D | `!@#$` |
| E | `%^&*` |
| F | `}{":` |
| G | `!#$%` |
| H | `@*&^` |
| I | `#)$%` |
| J | `^&@!` |
| K | `%*$#` |
| L | `&!@^` |
| M | `)(#%` |
| N | `!^$&` |
| O | `@%*#` |
| P | `#$&!` |
| Q | `^)!@` |
| R | `%#&$` |
| S | `!@*^` |
| T | `&$#%` |
| U | `*@!#` |
| V | `^%$&` |
| W | `#@!%` |
| X | `$^&*` |
| Y | `!)(@` |
| Z | `%&^#` |

## 4. Allowed Symbols

HELLBYTE uses these 17 symbols:

```text
! @ # $ % ^ & * ( ) } { " : ? > <
```

## 5. Commands

Every command code is 29 symbols long.

| Command | Symbol code |
|---|---|
| PRINT | `!@#$%^&*()}{":?><!@#$%^&*()}{` |
| INPUT | `@#$%^&*()}{":?><!@#$%^&*()}{:` |
| ENCODE | `#$%^&*()}{":?><!@#$%^&*()}{":` |
| DECODE | `$%^&*()}{":?><!@#$%^&*()}{":?` |
| IF | `%^&*()}{":?><!@#$%^&*()}{":?>` |
| ELSE | `^&*()}{":?><!@#$%^&*()}{":?><` |
| LOOP | `&*()}{":?><!@#$%^&*()}{":?><!` |
| MATH | `*()}{":?><!@#$%^&*()}{":?><!@` |
| CLEAR | `()}{":?><!@#$%^&*()}{":?><!@#` |
| EXIT | `)}{":?><!@#$%^&*()}{":?><!@#$` |

## 6. Encoding Text

To encode a word, replace each letter with its symbol code.

Put a space between each letter code.

Use `/` to represent a space between words.

Example:

```text
HELLO
```

Becomes:

```text
@*&^ %^&* &!@^ &!@^ @%*#
```

## 7. Command Examples

A PRINT command displays encoded text.

The format is:

```text
[29-symbol PRINT command] [encoded text]
```

An ENCODE command converts ordinary text into HELLBYTE symbols.

A DECODE command converts HELLBYTE symbols back into ordinary text.

INPUT asks the user to enter text.

CLEAR clears the terminal screen.

EXIT closes the interpreter.

IF, ELSE, LOOP, and MATH are reserved commands and may not be fully implemented in every version.

## 8. Important Notes

- Command codes must be exactly 29 symbols long.
- Keep spaces between encoded letter codes.
- Use `/` for spaces between words.
- Do not change the symbol alphabet unless you also update the interpreter.
- The command codes and alphabet must match the ones inside `hellbyte.py`.

## 9. Project Goal

HELLBYTE aims to become an advanced esoteric programming language with:

- Symbol-based instructions
- Encoded text
- Difficult-to-read programs
- More advanced commands
- Self-modifying code
- Unusual execution rules

**HELLBYTE — Code beyond readability.**