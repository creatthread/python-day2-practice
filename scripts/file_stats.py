from pathlib import Path
import csv
import logging


LOG_PATH = Path("output/file_stats.log")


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


def get_txt_files(folder: Path) -> list[Path]:
    return list(folder.glob("*.txt"))


def count_words(text: str) -> int:
    return len(text.split())


def analyze_file(file_path: Path) -> dict:
    with file_path.open("r", encoding="utf-8") as f:
        content = f.read()

    return {
        "file_name": file_path.name,
        "line_count": len(content.splitlines()),
        "char_count": len(content),
        "word_count": count_words(content),
    }


def save_to_csv(output_path: Path, rows: list[dict]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["file_name", "line_count", "char_count", "word_count"]
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    setup_logger()

    input_folder = Path("data/texts")
    output_file = Path("output/file_stats.csv")

    logging.info("开始统计目录: %s", input_folder)

    if not input_folder.exists():
        logging.error("目录不存在: %s", input_folder)
        return

    txt_files = get_txt_files(input_folder)
    if not txt_files:
        logging.warning("目录中没有找到 txt 文件: %s", input_folder)
        return

    results = []
    for file_path in txt_files:
        try:
            stats = analyze_file(file_path)
            results.append(stats)
            logging.info("已统计文件: %s", file_path.name)
        except Exception as e:
            logging.exception("统计文件失败: %s, 错误: %s", file_path.name, e)

    save_to_csv(output_file, results)
    logging.info("统计完成，结果已保存到: %s", output_file)


if __name__ == "__main__":
    main()
