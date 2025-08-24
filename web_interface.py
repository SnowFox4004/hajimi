import gradio as gr
from main import decode, encode, word_map_text


def text_converter(text: str, word_map: str, mode: str):
    if not len(set(word_map)) == len(word_map):
        return "ERROR: 映射字符不能出现重复", 0, 0
    word_map = list(word_map)

    if mode == "加密":
        function = encode
    elif mode == "解密":
        function = decode
    else:
        raise ValueError("请选择正确的模式")

    try:
        processed = function(text, word_map)
    except Exception as err:
        processed = f"ERROR: 处理出错 {err}"
    lenngth = len(processed)
    return processed, len(text), lenngth


demo = gr.Interface(
    fn=text_converter,
    inputs=[
        gr.TextArea(placeholder="点击输入文字", show_copy_button=True, lines=10),
        gr.Text(label="字符集(注意不能重复)", value=word_map_text),
        gr.Dropdown(choices=["加密", "解密"]),
    ],
    outputs=[
        gr.Textbox(label="输出文本", show_copy_button=True),
        gr.Number(label="输入长度"),
        gr.Number(label="输出长度"),
    ],
    # live=True,
    title="文本转换器",
)

demo.launch()
