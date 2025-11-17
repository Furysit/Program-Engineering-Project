from transformers import pipeline
import tempfile

class TranslationPipe:
    def __init__(self):
        self.__translation_pipe = pipeline("translation_en_to_ru", model="Helsinki-NLP/opus-mt-en-ru")

    def translate_and_save(self, texts):
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".txt")
        output_path = tmp.name
        tmp.close()
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("Перевод на Русский:\n\n")
            for i, text in enumerate(texts, 1):
                print(f"Translating page {i}")
                
                chunks = self.__split_text(text, 400)
                for chunk in chunks:
                    translated = self.__translation_pipe(chunk, max_length=400)[0]["translation_text"]
                    f.write(translated + "\n")
                f.write("\n--- Конец страницы ---\n\n")
        return output_path
    
    def __split_text(self, text, max_words):
        words = text.split()
        for i in range(0, len(words), max_words):
            yield " ".join(words[i:i + max_words])