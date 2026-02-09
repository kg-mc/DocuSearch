from config import connection



class Chunk:
    document_id: str 
    chunks_id : int | str
    content: str 
    def __init__(self, document_id = "", content = ""):
        self.document_id = document_id
        self.content = content
        self.save()
    def __str__(self):
        return f"Document(data={self.document_id}, content={self.content})"
    def get_document_id(self, id):
        try:
            
            cursor = connection.cursor()
            cursor.execute("SELECT document_id FROM chunks WHERE id = %s", (id,))
            document_id = cursor.fetchone()
            if document_id:
                return document_id[0]
            else:
                return 0
        except Exception as e:
            connection.rollback()
            return {"status": "error", "message": str(e)}
    def save(self):
        try:
            cursor = connection.cursor()
            cursor.execute("insert into chunks (document_id, text) values (%s, %s) RETURNING id", (self.document_id, self.content))
            self.chunks_id = cursor.fetchone()[0] # type: ignore
            cursor.close()
            connection.commit()
            return {"status": "success", "message": "Chunk grabado correctamente"}
        except Exception as e:
            connection.rollback()
            return {"status": "error", "message": str(e)}
        # Lógica para guardar el chunk en la base de datos
    def get_id(self, id):
        return self.chunks_id
    def assign_content_with_id(self, chunk_id):
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT text FROM chunks WHERE id = %s", (chunk_id,))
            content = cursor.fetchone()
            if content:
                self.content = content[0]
            cursor.close()
            connection.commit()
        except Exception as e:
            connection.rollback()
            return {"status": "error", "message": str(e)}
