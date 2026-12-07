# Módulo para revisar si un archivo existe en el disco
import os
# Módulo para leer y escribir archivos JSON
import json
# Clase que permite conectar con un modelo local de Ollama
from langchain_ollama import ChatOllama
# Importamos los tipos de mensaje y las funciones para convertirlos a/desde diccionarios
from langchain_core.messages import (
    SystemMessage,        # Mensaje con las instrucciones iniciales para el modelo
    HumanMessage,         # Mensaje del usuario
    messages_to_dict,     # Convierte objetos de mensaje en diccionarios (para guardar en JSON)
    messages_from_dict,   # Convierte diccionarios en objetos de mensaje (para cargar desde JSON)
)


class ModeloConPersistencia:
    # Constructor: se ejecuta al crear el objeto
    def __init__(self, archivo="historial.json"):
        # Creamos el modelo qwen2.5:3b con temperatura baja (respuestas más estables)
        self.modelo = ChatOllama(model="qwen2.5:3b", temperature=0.1)
        # Guardamos el nombre del archivo donde se almacenará la conversación
        self.archivo = archivo
        # Al iniciar, intentamos recuperar la conversación anterior (o empezamos una nueva)
        self.historial = self.cargar_historial()

    def cargar_historial(self):
        """Si existe el JSON, recupera la conversación; si no, empieza de cero."""
        # Revisamos si el archivo JSON ya existe en el disco
        if os.path.exists(self.archivo):
            # Abrimos el archivo en modo lectura ("r") con codificación UTF-8 (para tildes y ñ)
            with open(self.archivo, "r", encoding="utf-8") as f:
                # Leemos el JSON y lo convertimos en una lista de diccionarios de Python
                datos = json.load(f)
            # Avisamos al usuario que se recuperó la conversación
            print("Conversación anterior cargada.")
            # Reconstruimos los objetos SystemMessage, HumanMessage y AIMessage a partir de los diccionarios
            return messages_from_dict(datos)
        # Si no existe el archivo, devolvemos un historial nuevo con solo el mensaje del sistema
        return [SystemMessage(content="Eres un asistente que responde en español.")]

    def guardar_historial(self):
        """Convierte los mensajes a diccionarios y los escribe en el JSON."""
        # Abrimos el archivo en modo escritura ("w"); si existe, lo sobrescribe
        with open(self.archivo, "w", encoding="utf-8") as f:
            # messages_to_dict convierte los mensajes en diccionarios
            # json.dump los escribe en el archivo
            # ensure_ascii=False conserva tildes y ñ tal cual (no las convierte a \u00f1)
            # indent=2 deja el JSON ordenado y legible
            json.dump(messages_to_dict(self.historial), f, ensure_ascii=False, indent=2)

    def generar_respuesta(self):
        # Ciclo infinito: la conversación sigue hasta que el usuario escriba "salir"
        while True:
            # Pedimos al usuario que escriba su mensaje
            pregunta = input("\nUsuario: ")

            # Si escribe "salir" (en mayúsculas o minúsculas)...
            if pregunta.lower() == "salir":
                # ...guardamos la conversación en el JSON antes de cerrar
                self.guardar_historial()
                print("Conversación guardada. Saliendo...")
                # Rompemos el ciclo para terminar el programa
                break

            # Agregamos la pregunta del usuario al historial como HumanMessage
            self.historial.append(HumanMessage(content=pregunta))
            # Enviamos TODO el historial al modelo, así recuerda lo anterior
            respuesta = self.modelo.invoke(self.historial)
            # Mostramos solo el texto de la respuesta en consola
            print("IA: " + respuesta.content)
            # Agregamos la respuesta del modelo al historial para que la recuerde después
            self.historial.append(respuesta)
