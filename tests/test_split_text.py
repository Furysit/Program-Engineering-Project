from unittest.mock import patch
from pipelines.TranslationPipe import TranslationPipe


@patch("pipelines.TranslationPipe.pipeline")
def test_split_text(mock_pipeline):

    translator = TranslationPipe()

    text = " ".join([f"word{i}" for i in range(1000)])

    chunks = list(
        translator._TranslationPipe__split_text(
            text,
            max_words=400
        )
    )

    assert len(chunks) == 3

    assert len(chunks[0].split()) == 400
    assert len(chunks[1].split()) == 400
    assert len(chunks[2].split()) == 200