"""提示词链：上一步的输出是下一步的输入。

运行后会打印每条提示词和本地模拟响应，不调用真实模型。
"""

from shims.anthropic_sdk import create_message

OUTLINE = """为文章《AI 在医疗影像中的应用》拟定大纲。

读者：没有技术背景的医院管理人员
要求：分 3 个部分，每部分写明要回答的问题和需要查证的事实。"""

DRAFT = """根据 <outline> 撰写 300-400 字的初稿，读者是没有技术背景的医院管理人员。
缺少数据的地方写“[待查证]”，不要编造。

<outline>
{outline}
</outline>"""

EDIT = """编辑 <draft>：删去重复内容，改正语病，保留全部“[待查证]”标记。
先输出修改后的全文，再逐条列出改动和原因。

<draft>
{draft}
</draft>"""


def run_step(name, prompt):
    output = create_message(prompt)
    if not output.strip():
        raise RuntimeError(f"{name}没有返回内容，停止后续步骤")
    print(f"=== {name} ===\n{prompt}\n\n--- 输出 ---\n{output}\n")
    return output


def main():
    outline = run_step("第一步：大纲", OUTLINE)
    draft = run_step("第二步：初稿", DRAFT.format(outline=outline))
    run_step("第三步：编辑", EDIT.format(draft=draft))


if __name__ == "__main__":
    main()
