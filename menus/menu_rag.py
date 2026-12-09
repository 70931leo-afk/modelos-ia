from RAG.sinrag import SinRag
from RAG.cargar_documento import CargarDocumento
from RAG.dividir_chunks import dividir_documento
from RAG.embenddings import ComparadorEmbeddings
from RAG.buscar import Buscar
from RAG.rag_completo import ModeloRAG

class MenuRag(object):
    def __init__(self, rag):
        self.rag = rag

    def display_menu(self):
        print("=== Menú RAG ===")
        print("1. Modelo sin conocimiento del documento ")
        print("2. Cargar documento")
        print("3. Dividir documento en fragmentos")
        print("4. Embeddings de los fragmentos")
        print("5. Almacen vectorial y búsqueda de fragmentos")
        print("6. Modelo RAG (búsqueda + generación de respuesta)")
        print("0. Salir")

    def handle_choice(self, choice):
        if choice == "1":
            sin_rag = SinRag()
            pregunta = " "
            respuesta = sin_rag.preguntar(pregunta)
            print(respuesta)
        elif choice == "2":
            cargar_doc = CargarDocumento()
            cargar_doc.mostrar_documentos()
        elif choice == "3":
            dividir_doc = dividir_documento()
            dividir_doc.dividir()
        elif choice == "4":
            emmbed_comparator = ComparadorEmbeddings()
            emmbed_comparator.comparar()
        elif choice == "5":
            buscar = Buscar()
            buscar.buscar()
        elif choice == "6":
            rag = ModeloRAG()
            rag.generar_respuesta()
        elif choice == "0":
            print("Saliendo del menú RAG...")
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")

