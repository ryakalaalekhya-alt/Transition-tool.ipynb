
import gradio as gr
from deep_translator import GoogleTranslator

# Get supported languages
languages = GoogleTranslator().get_supported_languages(as_dict=True)

def translate_text(text, source, target):

    if not text.strip():
        return "Please enter some text!"

    try:
        translator = GoogleTranslator(
            source=source,
            target=target
        )

        result = translator.translate(text)
        return result

    except Exception as e:
        return "Error: " + str(e)


# Create interface
with gr.Blocks(theme=gr.themes.Soft()) as demo:

    gr.Markdown("# 🌍 Language Translation Tool")
    gr.Markdown("Translate text into different languages")

    with gr.Row():

        source = gr.Dropdown(
            choices=["auto"] + sorted(languages.keys()),
            value="auto",
            label="Source Language"
        )

        target = gr.Dropdown(
            choices=sorted(languages.keys()),
            value="telugu",
            label="Target Language"
        )

    input_text = gr.Textbox(
        lines=5,
        label="Enter Your Text",
        placeholder="Type your text here..."
    )

    translate_btn = gr.Button(
        "Translate",
        variant="primary"
    )

    output_text = gr.Textbox(
        lines=5,
        label="Translated Text"
    )

    translate_btn.click(
        translate_text,
        inputs=[input_text, source, target],
        outputs=output_text
    )

demo.launch()
