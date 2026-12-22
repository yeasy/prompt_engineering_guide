"""同一项任务的三种写法：直接提问、限定输出格式、补充背景。

运行后会打印每条提示词和本地模拟响应，不调用真实模型。
"""

from shims.anthropic_sdk import create_message

MINUTES = """小林周五前发出报价。
小陈负责核对地址，日期待定。
会议室下周开始装修。"""

DIRECT = f"总结这份会议纪要。\n\n{MINUTES}"

WITH_FORMAT = f"""从 <minutes> 中提取待办事项。

输出三列表格：事项、负责人、截止日期。
没有写明或尚未确定的信息填“未注明”，不要推测。

<minutes>
{MINUTES}
</minutes>"""

WITH_CONTEXT = f"""从 <minutes> 中提取待办事项，供项目经理在周一例会上逐项核对。

只收录有人需要完成的工作，不收录通知。
输出三列表格：事项、负责人、截止日期。
没有写明或尚未确定的信息填“未注明”，不要推测。

<minutes>
{MINUTES}
</minutes>"""


def show(title, prompt):
    print(f"=== {title} ===\n{prompt}\n\n--- 响应 ---\n{create_message(prompt)}\n")


def main():
    show("直接提问", DIRECT)
    show("限定输出格式", WITH_FORMAT)
    show("补充背景", WITH_CONTEXT)


if __name__ == "__main__":
    main()
