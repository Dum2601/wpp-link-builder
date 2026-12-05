from src.controller.url_char import url_characters


def spaces_n_formaters(text: str) -> str:
    for char, encoded in url_characters["espacos_e_formatacao"].items():
        text = text.replace(char, encoded)

    return text


def reserved_chars(text: str) -> str:
    for char, encoded in url_characters["caracteres_reservados"].items():
        text = text.replace(char, encoded)

    return text


def punctuation(text: str) -> str:
    for char, encoded in url_characters["pontuacao"].items():
        text = text.replace(char, encoded)

    return text


def accents_utf8(text: str) -> str:
    for char, encoded in url_characters["acentos_utf8"].items():
        text = text.replace(char, encoded)

    return text


def format_text(text: str) -> str:
    text = spaces_n_formaters(text)
    text = reserved_chars(text)
    text = punctuation(text)
    text = accents_utf8(text)

    return text


if __name__ == "__main__":
    texto = "Texto de exemplo \n Olá! Tudo bem?"

    print(format_text(texto))