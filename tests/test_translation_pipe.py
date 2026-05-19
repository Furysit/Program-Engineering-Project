from unittest.mock import patch, MagicMock
from pipelines.TranslationPipe import TranslationPipe
import os


@patch("pipelines.TranslationPipe.pipeline")
def test_translate_and_save(mock_pipeline):

    mock_translator = MagicMock()

    mock_translator.side_effect = [
        [{"translation_text": "Привет"}],
        [{"translation_text": "Мир"}]
    ]

    mock_pipeline.return_value = mock_translator

    translator = TranslationPipe()

    result_file = translator.translate_and_save(
        ["Hello", "World"]
    )

    assert os.path.exists(result_file)

    with open(result_file, "r", encoding="utf-8") as f:
        content = f.read()

    assert "Привет" in content
    assert "Мир" in content
    assert "Конец страницы" in content