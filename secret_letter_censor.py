import re
import sys
from pathlib import Path


CENSORED = "[censored]"


GEO_KEYWORDS_PATTERN = re.compile(
    r"\b("
    r"город|г\.|улица|ул\.|проспект|пр-т|переулок|пер\.|площадь|пл\.|"
    r"дом|д\.|корпус|корп\.|квартира|кв\.|область|край|район|"
    r"республика|страна|поселок|посёлок|деревня"
    r")\s+[А-ЯЁA-Z][а-яёa-zA-ZА-ЯЁ\-]+"
    r"(?:\s+[А-ЯЁA-Z][а-яёa-zA-ZА-ЯЁ\-]+)?",
    re.IGNORECASE,
)

GEO_NAMES_PATTERN = re.compile(
    r"\b("
    r"Россия|Московская область|Москва|Санкт-Петербург|Нижний Новгород|"
    r"Химки|Казань|Екатеринбург|Новосибирск|Самара|Воронеж|Краснодар|"
    r"Тверская|Молодежная|Молодёжная"
    r")\b",
    re.IGNORECASE,
)

PHONE_PATTERN = re.compile(
    r"(?<!\d)(?:\+7|8)"
    r"[\s\-]?\(?\d{3}\)?"
    r"[\s\-]?\d{3}"
    r"[\s\-]?\d{2}"
    r"[\s\-]?\d{2}(?!\d)"
)

PERSON_PATTERN = re.compile(
    r"\b[А-ЯЁ][а-яё]+(?:-[А-ЯЁ][а-яё]+)?\s+[А-ЯЁ][а-яё]+(?:-[А-ЯЁ][а-яё]+)?\b"
)

SINGLE_NAME_PATTERN = re.compile(
    r"\b("
    r"Иван|Петр|Пётр|Анна|Сергей|Мария|Алексей|Дмитрий|Ольга|Елена|"
    r"Петров|Смирнова|Иванов|Соколова|Кузнецов"
    r")\b"
)


def censor_text(text: str) -> str:
    text = PHONE_PATTERN.sub(CENSORED, text)
    text = GEO_KEYWORDS_PATTERN.sub(CENSORED, text)
    text = GEO_NAMES_PATTERN.sub(CENSORED, text)
    text = PERSON_PATTERN.sub(CENSORED, text)
    text = SINGLE_NAME_PATTERN.sub(CENSORED, text)

    text = re.sub(r"(?:\[censored\][,\s]*){2,}", CENSORED + " ", text)

    return text


def read_text_file(file_path: Path) -> str:
    if not file_path.exists():
        raise FileNotFoundError(f"Файл не найден: {file_path}")

    return file_path.read_text(encoding="utf-8")


def write_text_file(file_path: Path, text: str) -> None:
    file_path.write_text(text, encoding="utf-8")


def main() -> None:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input.txt")
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("output.txt")

    try:
        original_text = read_text_file(input_path)
        censored_text = censor_text(original_text)
        write_text_file(output_path, censored_text)

        print("Обработка завершена.")
        print(f"Исходный файл: {input_path}")
        print(f"Результат сохранен в файл: {output_path}")

    except FileNotFoundError as error:
        print(f"Ошибка: {error}")
        sys.exit(1)
    except OSError as error:
        print(f"Ошибка при работе с файлом: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()