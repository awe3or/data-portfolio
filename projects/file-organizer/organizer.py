"""
ПОРЯДОК В ПАПКЕ — Итоговый проект
Скрипт для организации файлов по папкам с конвертацией webp → jpg.
"""

import os
import shutil
from PIL import Image

# ──────────────────────────────────────────────
# КОНФИГУРАЦИЯ: расширения → имя папки назначения
# ──────────────────────────────────────────────
EXTENSION_MAP: dict[str, str] = {
    # Изображения
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".bmp": "Images", ".tiff": "Images",
    ".svg": "Images", ".ico": "Images", ".heic": "Images",
    ".webp": "Images",           # webp тоже идёт в Images (после конвертации)
    # Документы
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents",
    ".txt": "Documents", ".odt": "Documents", ".rtf": "Documents",
    ".xls": "Documents", ".xlsx": "Documents", ".ppt": "Documents",
    ".pptx": "Documents", ".csv": "Documents",
    # Архивы
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives",
    ".tar": "Archives", ".gz": "Archives", ".bz2": "Archives",
    # Видео
    ".mp4": "Videos", ".avi": "Videos", ".mkv": "Videos",
    ".mov": "Videos", ".wmv": "Videos", ".flv": "Videos",
    # Аудио
    ".mp3": "Audio", ".wav": "Audio", ".flac": "Audio",
    ".aac": "Audio", ".ogg": "Audio", ".wma": "Audio",
    # Код
    ".py": "Code", ".js": "Code", ".html": "Code", ".css": "Code",
    ".java": "Code", ".cpp": "Code", ".c": "Code", ".ts": "Code",
    ".json": "Code", ".xml": "Code", ".yaml": "Code", ".yml": "Code",
}

# Папка для файлов без расширения / неизвестных типов
UNKNOWN_FOLDER = "Others"

# ──────────────────────────────────────────────
# Цвета для консоли
# ──────────────────────────────────────────────
class C:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    RED    = "\033[91m"
    BLUE   = "\033[94m"
    GRAY   = "\033[90m"


# ──────────────────────────────────────────────
# Вспомогательные функции
# ──────────────────────────────────────────────

def print_banner() -> None:
    """Приветственный баннер."""
    banner = f"""
{C.CYAN}{C.BOLD}╔══════════════════════════════════════════╗
║         ПОРЯДОК В ПАПКЕ  v1.0            ║
║   Автоматический органайзер файлов       ║
╚══════════════════════════════════════════╝{C.RESET}
"""
    print(banner)


def get_target_folder(extension: str) -> str:
    """Вернуть имя папки назначения по расширению файла."""
    return EXTENSION_MAP.get(extension.lower(), UNKNOWN_FOLDER)


def ensure_folder(directory: str, folder_name: str) -> str:
    """Создать папку внутри directory, если её нет. Вернуть полный путь."""
    path = os.path.join(directory, folder_name)
    if not os.path.exists(path):
        os.mkdir(path)
        print(f"  {C.BLUE}[+] Создана папка:{C.RESET} {folder_name}")
    return path


def convert_webp_to_jpg(src_path: str, dest_folder: str) -> str | None:
    """
    Конвертировать webp → jpg, сохранить в dest_folder.
    Вернуть путь к новому файлу или None при ошибке.
    """
    base_name = os.path.splitext(os.path.basename(src_path))[0]
    dest_path = os.path.join(dest_folder, base_name + ".jpg")

    # Если файл с таким именем уже есть — добавить суффикс
    counter = 1
    while os.path.exists(dest_path):
        dest_path = os.path.join(dest_folder, f"{base_name}_{counter}.jpg")
        counter += 1

    try:
        with Image.open(src_path) as img:
            rgb = img.convert("RGB")
            rgb.save(dest_path, "JPEG", quality=95)
        os.remove(src_path)          # удалить исходный webp
        return dest_path
    except Exception as exc:
        print(f"  {C.RED}[!] Ошибка конвертации {os.path.basename(src_path)}: {exc}{C.RESET}")
        return None


def safe_move(src: str, dest_folder: str) -> str | None:
    """
    Переместить файл в dest_folder.
    Если файл с таким именем уже существует — добавить суффикс.
    Вернуть путь назначения или None при ошибке.
    """
    base = os.path.basename(src)
    name, ext = os.path.splitext(base)
    dest = os.path.join(dest_folder, base)

    counter = 1
    while os.path.exists(dest):
        dest = os.path.join(dest_folder, f"{name}_{counter}{ext}")
        counter += 1

    try:
        shutil.move(src, dest)
        return dest
    except Exception as exc:
        print(f"  {C.RED}[!] Ошибка перемещения {base}: {exc}{C.RESET}")
        return None


# ──────────────────────────────────────────────
# Основная функция организации папки
# ──────────────────────────────────────────────

def organize_folder(directory: str) -> None:
    """Главная логика: перебрать файлы и разложить по папкам."""

    if not os.path.isdir(directory):
        print(f"{C.RED}[!] Папка не найдена: {directory}{C.RESET}")
        return

    # Имена служебных папок, чтобы не трогать их содержимое
    managed_folders = set(EXTENSION_MAP.values()) | {UNKNOWN_FOLDER}

    # Счётчики для отчёта
    stats: dict[str, list[str]] = {}   # folder_name → [filename, ...]
    converted: list[tuple[str, str]] = []   # [(old_name, new_name), ...]
    errors: list[str] = []
    skipped = 0

    print(f"\n{C.BOLD}Сканирование:{C.RESET} {directory}\n")

    entries = os.listdir(directory)
    files = [
        e for e in entries
        if os.path.isfile(os.path.join(directory, e))
    ]

    if not files:
        print(f"{C.YELLOW}В папке нет файлов для обработки.{C.RESET}")
        return

    print(f"{C.GRAY}Найдено файлов: {len(files)}{C.RESET}\n")
    print(f"{'─'*50}")

    for filename in files:
        src_path = os.path.join(directory, filename)
        _, ext = os.path.splitext(filename)

        # Файлы без расширения
        if not ext:
            folder_name = UNKNOWN_FOLDER
        else:
            folder_name = get_target_folder(ext)

        dest_folder = ensure_folder(directory, folder_name)

        # ── Конвертация webp → jpg ──────────────────
        if ext.lower() == ".webp":
            print(f"  {C.YELLOW}⟳ Конвертация:{C.RESET} {filename} → jpg")
            result = convert_webp_to_jpg(src_path, dest_folder)
            if result:
                new_name = os.path.basename(result)
                converted.append((filename, new_name))
                stats.setdefault(folder_name, []).append(new_name)
                print(f"  {C.GREEN}✔ Конвертировано и перемещено:{C.RESET} "
                      f"{filename} → {folder_name}/{new_name}")
            else:
                errors.append(filename)
            print(f"{'─'*50}")
            continue

        # ── Обычное перемещение ─────────────────────
        result = safe_move(src_path, dest_folder)
        if result:
            stats.setdefault(folder_name, []).append(filename)
            print(f"  {C.GREEN}✔ Перемещён:{C.RESET} {filename} "
                  f"{C.GRAY}→{C.RESET} {folder_name}/")
        else:
            errors.append(filename)

        print(f"{'─'*50}")

    # ──────────────────────────────────────────────
    # Итоговый отчёт
    # ──────────────────────────────────────────────
    total_moved = sum(len(v) for v in stats.values())

    print(f"\n{C.CYAN}{C.BOLD}{'═'*50}")
    print("              ИТОГОВЫЙ ОТЧЁТ")
    print(f"{'═'*50}{C.RESET}")

    print(f"\n{C.BOLD}Всего обработано файлов:{C.RESET} {len(files)}")
    print(f"{C.BOLD}Успешно перемещено:     {C.RESET} {total_moved}")
    print(f"{C.BOLD}Ошибок:                 {C.RESET} {len(errors)}")

    if stats:
        print(f"\n{C.BOLD}По папкам:{C.RESET}")
        for folder, fnames in sorted(stats.items()):
            print(f"  {C.CYAN}{folder}{C.RESET} ({len(fnames)} файл(ов)):")
            for fn in fnames:
                print(f"    • {fn}")

    if converted:
        print(f"\n{C.BOLD}Конвертировано webp → jpg ({len(converted)}):{C.RESET}")
        for old, new in converted:
            print(f"  {C.YELLOW}{old}{C.RESET} → {C.GREEN}{new}{C.RESET}")

    if errors:
        print(f"\n{C.RED}{C.BOLD}Файлы с ошибками ({len(errors)}):{C.RESET}")
        for fn in errors:
            print(f"  {C.RED}✘ {fn}{C.RESET}")

    print(f"\n{C.CYAN}{C.BOLD}{'═'*50}{C.RESET}\n")


# ──────────────────────────────────────────────
# Точка входа
# ──────────────────────────────────────────────

def main() -> None:
    print_banner()

    while True:
        folder_path = input(
            f"{C.BOLD}Введите путь к папке{C.RESET} "
            f"(или {C.YELLOW}Enter{C.RESET} для текущей директории): "
        ).strip()

        if not folder_path:
            folder_path = os.getcwd()

        # Убрать кавычки, которые иногда вставляет Windows при перетаскивании
        folder_path = folder_path.strip('"').strip("'")

        organize_folder(folder_path)

        again = input(
            f"{C.BOLD}Обработать папку ещё раз? {C.RESET}"
            f"[{C.GREEN}да{C.RESET}/{C.RED}нет{C.RESET}]: "
        ).strip().lower()

        if again not in ("да", "д", "yes", "y", "1"):
            print(f"\n{C.GREEN}До свидания! Порядок наведён 🗂️{C.RESET}\n")
            break


if __name__ == "__main__":
    main()
