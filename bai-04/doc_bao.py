from collections import deque

MAX_BACK = 5


class Reader:
    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=MAX_BACK)
        self.forward = []


def check_code(text):
    code = text.strip().upper()
    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")
    return code


def visit(reader, text):
    code = check_code(text)
    if code == reader.current:
        raise ValueError(f"Bạn đang đọc bài {code}")
    reader.back.append(reader.current)
    reader.forward.clear()
    reader.current = code
    return code


def go_back(reader):
    if len(reader.back) == 0:
        raise ValueError("Không có bài để quay lại")
    reader.forward.append(reader.current)
    reader.current = reader.back.pop()
    return reader.current


def go_forward(reader):
    if len(reader.forward) == 0:
        raise ValueError("Không có bài để tiến tới")
    reader.back.append(reader.current)
    reader.current = reader.forward.pop()
    return reader.current


def history(reader, which):
    if which == "back":
        return list(reversed(reader.back))
    if which == "forward":
        return list(reversed(reader.forward))
    raise ValueError("Loại lịch sử không hợp lệ")
