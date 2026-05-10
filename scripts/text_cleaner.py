from pathlib import Path
import logging
import re


LOG_PATH = Path("output/text_cleaner.log")


def setup_logger() -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(LOG_PATH, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )


def read_text(file_path: Path) -> str:
    with file_path.open("r", encoding="utf-8") as f:
        return f.read()


def clean_text(text: str) -> str:
    cleaned_lines = []
    for line in text.splitlines():
        line = line.strip()
        line = re.sub(r"\s+", " ", line)
        if line:
            cleaned_lines.append(line)
    return "\n".join(cleaned_lines)


def save_text(file_path: Path, text: str) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    setup_logger()

    input_path = Path("data/input.txt")
    output_path = Path("output/cleaned.txt")

    logging.info("开始清洗文本，输入文件: %s", input_path)

    try:
        raw_text = read_text(input_path)
        cleaned_text = clean_text(raw_text)
        save_text(output_path, cleaned_text)
        logging.info("文本清洗完成，输出文件: %s", output_path)
    except FileNotFoundError:
        logging.error("输入文件不存在: %s", input_path)
    except Exception as e:
        logging.exception("处理文本时发生未知错误: %s", e)


if __name__ == "__main__":
    main()
