from langchain_ollama import ChatOllama
from langchain_core.messages import (SystemMessage, HumanMessage)

class ModeloConMemoria:
    def __init__(self):
        self.modelo = ChatOllama(model="qwen2.5:3b", temperature=0.1)
        self.historial = [SystemMessage(content="Eres un asistente que responde en español.")]  # Lista para almacenar el historial de mensajes

    def generar_respuesta(self):
        while True:
            preguntaa = input("\nUsuario: ")

            if preguntaa.lower() == "salir":
                print("Saliendo del modelo con memoria...")
                break

            # Agregar la pregunta del usuario al historial
            self.historial.append(HumanMessage(content=preguntaa))

            # Enviar la conversacion completa al modelo para generar la respuesta
            respuesta = self.modelo.invoke(self.historial)

            #Mostrar la respuesta en la consola
            print("IA: " + respuesta.content)
            
            # Agregar la respuesta del modelo al historial
            self.historial.append(respuesta)
