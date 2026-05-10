from pathlib import Path
import logging
from datetime import datetime


LOG_PATH = Path("output/simple_chat.log")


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


class SimpleChatBot:
    def __init__(self, name: str):
        self.name = name

    def reply(self, question: str) -> str:
        q = question.strip().lower()

        if "rag" in q:
            return "RAG 是检索增强生成：先检索资料，再基于资料生成回答。"
        if "fastapi" in q:
            return "FastAPI 是一个用 Python 快速构建 API 服务的框架。"
        if "python" in q:
            return "Python 很适合做脚本、后端开发和 AI 应用。"
        if "你好" in question:
            return f"你好，我是 {self.name}。"
        return f"这是一个示例回答。你刚才问的是：{question}"

    def chat_once(self, question: str) -> str:
        if not question.strip():
            raise ValueError("问题不能为空")
        return self.reply(question)


def main() -> None:
    setup_logger()
    bot = SimpleChatBot("DemoBot")

    print("欢迎使用简单聊天机器人，输入 exit 或 quit 退出。")

    while True:
        try:
            question = input("你: ").strip()

            if question.lower() in {"exit", "quit"}:
                print("聊天结束。")
                logging.info("用户结束了对话")
                break

            answer = bot.chat_once(question)
            print(f"{bot.name}: {answer}")

            logging.info(
                "time=%s | question=%s | answer=%s",
                datetime.now().isoformat(),
                question,
                answer
            )

        except ValueError as e:
            print(f"输入错误: {e}")
            logging.warning("输入错误: %s", e)
        except KeyboardInterrupt:
            print("\n检测到手动中断，程序退出。")
            logging.info("用户通过 Ctrl+C 中断程序")
            break
        except Exception as e:
            print(f"发生错误: {e}")
            logging.exception("聊天过程中出现未知错误: %s", e)


if __name__ == "__main__":
    main()
