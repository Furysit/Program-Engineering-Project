import streamlit as st
from pipelines.TranslationPipe import TranslationPipe
from pipelines.ReadingPipe import ReadTextPipe
import tempfile
import os

st.title("Hello it's an APP that will translate Title from EN to RUS")

if "translated_path" not in st.session_state:
    st.session_state.translated_path = None

pdf_file = st.file_uploader("Select a PDF", type="pdf")

if pdf_file is not None and st.session_state.translated_path is None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(pdf_file.read())
        temp_pdf_path = tmp_file.name  

    st.write(f"Файл сохранён во временную директорию: `{temp_pdf_path}`")

    try:
        reader = ReadTextPipe()
        translator = TranslationPipe()

        text_pages = reader.extract_text_from_pdf(pdf_path=temp_pdf_path)
        output_txt = translator.translate_and_save(text_pages)  

        st.session_state.translated_path = output_txt
        st.success("Перевод завершён!")

    except Exception as e:
        st.error(f"Ошибка при обработке: {e}")

if st.session_state.translated_path and os.path.exists(st.session_state.translated_path):
    with open(st.session_state.translated_path, "rb") as f:
        st.download_button(
            "Download translated TXT",
            data=f,
            file_name="translated_text.txt",
            mime="application/pdf"
        )