from unittest.mock import patch, MagicMock
from pipelines.ReadingPipe import ReadTextPipe


@patch("pipelines.ReadingPipe.pipeline")
def test_extract_text_from_pdf(mock_pipeline):

    mock_pipe = MagicMock()

    mock_pipe.side_effect = [
        [{"generated_text": "Page 1 text"}],
        [{"generated_text": "Page 2 text"}]
    ]

    mock_pipeline.return_value = mock_pipe

    reader = ReadTextPipe()

    with patch.object(
            reader,
            "_ReadTextPipe__convert_pdf_to_images",
            return_value=["page1.png", "page2.png"]
    ):

        result = reader.extract_text_from_pdf("fake.pdf")

    assert result == [
        "Page 1 text",
        "Page 2 text"
    ]

    assert mock_pipe.call_count == 2