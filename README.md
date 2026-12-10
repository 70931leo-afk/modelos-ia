# Cambios realizados al proyecto

- **Documento nuevo:** se agregó `RAG/ciberseguridad.pdf` (Guía de ciberseguridad para el uso seguro de redes y dispositivos de telecomunicaciones en apoyo al teletrabajo, SCT, 2020) y se eliminó el anterior, `RAG/reglamento_laboratorio.pdf`.
- **`RAG/config.py`:** se cambió la ruta del PDF al nuevo documento.
- **`RAG/indice.json`:** se regeneró con el nuevo documento.
- **`app.py`:** interfaz web con Flask para usar el RAG desde el navegador. Reutiliza `ModeloRAG` sin modificarlo.
- **`requirements.txt`:** lista de librerías del proyecto.