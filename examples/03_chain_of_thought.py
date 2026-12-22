"""思维链提示：要求先写出可以检查的中间步骤，再给出答案。

运行后会打印每条提示词和本地模拟响应，不调用真实模型。
"""

from shims.anthropic_sdk import create_message

ARITHMETIC = """一个农场养了鸡和兔子，共 25 个头、70 条腿。鸡和兔子各有多少只？

先列出方程，再逐步求解，然后把结果代回两个条件检验。
最后单独一行写出答案，格式为“答案：鸡 X 只，兔 Y 只”。"""

LOGIC = """只根据下面的前提推理，不考虑前提在现实中是否成立。

前提：
1. 所有鸟都有羽毛。
2. 所有有羽毛的动物都会飞。
3. 鸡是鸟。

问题：由这些前提能否推出“鸡会飞”？
逐步写出推理，每一步注明用到的前提编号，最后回答“能”或“不能”。
如果某条前提与事实不符，在结论之后单独指出。"""


def show(title, prompt):
    print(f"=== {title} ===\n{prompt}\n\n--- 响应 ---\n{create_message(prompt)}\n")


def main():
    show("鸡兔同笼", ARITHMETIC)
    show("形式推理", LOGIC)


if __name__ == "__main__":
    main()
