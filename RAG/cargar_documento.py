"""
PASO 1 - Cargar el documento.

Un "loader" lee un archivo y lo convierte en objetos Document de LangChain.
Cada Document tiene dos partes:
    page_content -> el texto
    metadata     -> datos sobre el texto (archivo de origen, número de página...)

PyPDFLoader crea un Document por cada página del PDF.

Qué observar:
    - Cuántos Document se crearon (uno por página).
    - Qué guarda la metadata: la usaremos en el paso 5 para citar la página.

Experimento:
    Probar con un PDF escaneado (una imagen sin texto seleccionable):
    page_content queda vacío, porque el loader extrae texto, no lee imágenes.
"""
from langchain_community.document_loaders import PyPDFLoader
from RAG.config import RUTA_PDF

class CargarDocumento(object):
        def __init__(self):
                self.loader = PyPDFLoader(RUTA_PDF)

        def mostrar_documentos(self):
                self.documentos = self.loader.load()
                print(f"Se cargaron {len(self.documentos)} documentos (uno por página).")
                return self.documentos

                """
                for doc in self.documentos:
                        print("-" * 60)
                        print("Metadata:", doc.metadata)
                        print(f"Caracteres: {len(doc.page_content)}")
                        print("Inicio del texto:")
                        print(doc.page_content[:200], "...")

                """