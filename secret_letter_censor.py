import sys
from pathlib import Path


def read_text_file(file_path: Path) -> str:
    return file_path.read_text(encoding="utf-8")


def write_text_file(file_path: Path, text: str) -> None:
    file_path.write_text(text, encoding="utf-8")


def main() -> None:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("input.txt")
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("output.txt")

    original_text = read_text_file(input_path)
    write_text_file(output_path, original_text)

    print("Обработка завершена.")
    print(f"Исходный файл: {input_path}")
    print(f"Результат сохранен в файл: {output_path}")


if __name__ == "__main__":
    main()