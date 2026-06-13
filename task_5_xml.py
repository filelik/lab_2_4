# -*- coding: utf-8 -*-
import os

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM = "\033[2m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def title(t):
    print(CYAN + BOLD + "╔" + "═" * (len(t) + 4) + "╗")
    print("║  " + t + "  ║")
    print("╚" + "═" * (len(t) + 4) + "╝" + RESET)


def ok(t):
    print(GREEN + "✓ " + str(t) + RESET)


def err(t):
    print(RED + "✗ " + str(t) + RESET)


def ask(prompt, default=None):
    value = input(CYAN + prompt + (f" [{default}]" if default else "") + ": " + RESET).strip()
    return value if value else default


class XMLError(Exception):
    def __init__(self, message, position, text):
        line = text[:position].count("\n") + 1
        super().__init__(f"{message}, строка {line}")


def validate_xml(text):
    stack = []
    i = 0

    while i < len(text):
        if text[i] == "<":
            j = text.find(">", i + 1)

            if j == -1:
                raise XMLError("Тег не закрыт", i, text)

            tag = text[i + 1:j].strip()

            if not tag:
                raise XMLError("Пустой тег", i, text)

            if tag.startswith("?") or tag.startswith("!"):
                i = j + 1
                continue

            if tag.startswith("/"):
                name = tag[1:].strip()

                if not stack:
                    raise XMLError(f"Лишний закрывающий тег </{name}>", i, text)

                if stack[-1] != name:
                    raise XMLError(f"Неверный закрывающий тег </{name}>", i, text)

                stack.pop()

            elif tag.endswith("/"):
                pass

            else:
                name = tag.split()[0]
                stack.append(name)

            i = j + 1
        else:
            i += 1

    if stack:
        raise XMLError(f"Не закрыт тег <{stack[-1]}>", len(text), text)

    return True


def parse_simple_xml(text):
    validate_xml(text)
    return {
        "type": "xml_document",
        "content": text.strip()
    }


def serialize_xml(tag, data, indent=2, level=0):
    spaces = " " * indent * level

    if isinstance(data, dict):
        inner = "\n".join(
            serialize_xml(key, value, indent, level + 1)
            for key, value in data.items()
        )
        return f"{spaces}<{tag}>\n{inner}\n{spaces}</{tag}>"

    return f"{spaces}<{tag}>{data}</{tag}>"


def main():
    clear()
    title("Задание 5 — XML без библиотек")

    path = ask("XML файл", "sample.xml")

    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as file:
            file.write("<student><name>Anna</name><mark>5</mark></student>")

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    try:
        validate_xml(text)
        ok("XML валиден")

        print("\nДесериализация:")
        print(parse_simple_xml(text))

        print("\nСериализация примера:")
        print(serialize_xml("student", {
            "name": "Anna",
            "mark": 5
        }))

    except XMLError as error:
        err(error)


if __name__ == "__main__":
    main()