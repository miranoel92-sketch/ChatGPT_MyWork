"""Проверка файлов проекта без подключения к информационной базе."""

from pathlib import Path
import re
import xml.etree.ElementTree as ET


def check(root):
    errors = 0
    counts = {".xml": 0, ".bsl": 0}
    for directory in ("src", "extensions"):
        for path in (root / directory).rglob("*"):
            suffix = path.suffix.lower()
            if suffix not in counts or not path.is_file():
                continue
            counts[suffix] += 1
            try:
                if suffix == ".xml":
                    ET.parse(path)
                else:
                    path.read_text(encoding="utf-8-sig")
            except (OSError, UnicodeError, ET.ParseError, LookupError) as error:
                print(f"{path}: {error}")
                errors += 1
    print(f"XML: {counts['.xml']}, BSL: {counts['.bsl']}")

    path = root / "SSCC_2.txt"
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines:
        print(f"{path}: пустой файл")
        errors += 1
    for number, line in enumerate(lines, 1):
        if not re.fullmatch(r"\(00\)[0-9]{18}", line):
            print(f"{path}:{number}: неверный формат SSCC")
        elif sum(int(c) * (3 if i % 2 == 0 else 1)
                 for i, c in enumerate(line[4:])) % 10:
            print(f"{path}:{number}: неверная контрольная цифра")
        else:
            continue
        errors += 1
    print(f"SSCC: строк {len(lines)}, уникальных {len(set(lines))}. Ошибок: {errors}")
    return errors


if __name__ == "__main__":
    raise SystemExit(int(bool(check(Path(__file__).resolve().parents[1]))))
