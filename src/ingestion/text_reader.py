# src/ingestion/text_reader.py

def extract_text_from_txt(file_path: str) -> str:
    """
    Reads text from a .txt file and returns it.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except Exception as e:
        raise RuntimeError(f"Failed to read TXT file: {e}")
