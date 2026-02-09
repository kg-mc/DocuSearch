from api.schemas.document import DocumentCreate
from config import connection
from utils.text_spliter import split_text
from pydantic import Field, ConfigDict
from typing import Optional, List
from models.chunks import Chunk

class Document(DocumentCreate):

    chunks: List[Chunk] = Field(default_factory=list)
    document_id: Optional[int | str] = None
    model_config = ConfigDict(
        arbitrary_types_allowed=True
    )

    def save(self):
        #guardamos en la bd el documento y obtenemos su id
        try:
            cursor = connection.cursor()
            cursor.execute("INSERT INTO documents (title) VALUES (%s) RETURNING id", (self.title,))
            self.document_id = cursor.fetchone()[0] # type: ignore
            cursor.close()
            connection.commit()
            # generamos los chunks
            self.generate_chunks()
            return {"status": "success", "message": "Documento grabado correctamente"}
        except Exception as e:
            connection.rollback()
            return {"status": "error", "message": str(e)}

    def get_id(self,):
        return self.document_id

    def get_title(self,) -> str:
        return self.title

    def generate_chunks(self):
        if self.content:
            chunk_contents = split_text(self.content)
            self.chunks = [Chunk(document_id=str(self.document_id), content=chunk) for chunk in chunk_contents]
        
    def __str__(self):
        return f"Document(id={self.document_id}, title={self.title}, chunks={len(self.chunks)})"
    def assign_tittle_with_id(self, id):
        self.document_id = id
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT title FROM documents WHERE id = %s", (id,))
            title = cursor.fetchone()
            if title:
                self.title = title[0]
            cursor.close()
            connection.commit()
        except Exception as e:
            connection.rollback()
            return {"status": "error", "message": str(e)}

        # Lógica para dividir el texto en chunks
