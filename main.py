import sys

# Windows 控制台默认不是 UTF-8，中文会变乱码，这里强制切一下
if sys.platform == "win32":
    import ctypes
    ctypes.windll.kernel32.SetConsoleOutputCP(65001)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def analyze(text):
    """统计一段文字的基本信息，返回一个字典。"""
    lines = text.splitlines()
    total = len(text)
    no_space = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
    return {
        "字符数": total,
        "去掉空格": no_space,
        "行数": len(lines),
    }


def main():
    print("把文字粘贴进来，输入完成后按 Enter，再按 Ctrl+Z 回车（Windows）：")
    print("-" * 40)

    chunks = []
    while True:
        try:
            chunks.append(input())
        except EOFError:
            break

    text = "\n".join(chunks)

    if not text.strip():
        print("没有输入内容。")
        return

    result = analyze(text)

    print("-" * 40)
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
