from langchain_text_splitters import RecursiveCharacterTextSplitter
#import pytest

#recortamos el texto en tokens de tamaño 500 con un overlap de 10 para no perder el contexto
#text_splitter = TokenTextSplitter(chunk_size=500, chunk_overlap=10)
text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    model_name="gpt-4",
    chunk_size=500,
    chunk_overlap=100,
    separators=[".\n\n", ".\n", " ", ""]
)
def split_text(text:str) -> list[str]:
    return text_splitter.split_text(text)

""" @pytest.mark.parametrize("texto,esperado", [
    ("Hola mundo.", ["Hola mundo."]),
    ("Primera frase. Segunda frase.", ["Primera frase.", "Segunda frase."]),
    ("Texto " * 100, [...])  # Un texto largo que se divide en múltiples chunks
]) """