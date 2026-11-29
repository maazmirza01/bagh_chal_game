import os

RESET  = "\033[0m"    # back to normal text
BOLD   = "\033[1m"
YELLOW = "\033[33m"
CYAN   = "\033[36m"
GREY   = "\033[90m"

COLOUR_ON = True

def enable_ansi():
    os.system("")

def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def paint(text, *styles):
    if COLOUR_ON == False:
        return text
    else:
        joined_str = ""
        for style in styles:
            joined_str = joined_str + style
        joined_str += text + RESET

        return joined_str

