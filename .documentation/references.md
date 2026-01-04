# 🗺️ Mapa de Referencias Técnicas

Este proyecto es un orquestador que combina lo mejor de los siguientes repositorios:

### 🛠️ Procesamiento de Texto y Libros
* **Base de Conversión (Calibre/Gradio):** [DrewThomasson/ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook)
    * *Uso:* Copiar la lógica de limpieza de texto y soporte de formatos (.epub, .mobi, .pdf).

### ⚡ Motores de Audio (Inference Engines)
* **Eficiencia y Edge-TTS:** [p0n1/epub_to_audiobook](https://github.com/p0n1/epub_to_audiobook)
    * *Uso:* Extraer el motor de Microsoft Edge para el modo "Ultra-Light" (acentos regionales de Perú/ES).
* **Implementación de F5-TTS:** [quantumlump/eBook_to_audiobook_with_F5-TTS](https://github.com/quantumlump/eBook_to_audiobook_with_F5-TTS)
    * *Uso:* Inspiración para integrar el modelo F5-TTS sin romper dependencias.
* **VibeVoice (Calidad Superior):** [voicepowered-ai/VibeVoice-finetuning](https://github.com/voicepowered-ai/VibeVoice-finetuning)
    * *Uso:* Referencia para cargar modelos pesados con finetuning emocional.
* **Chatterbox (Velocidad Local):** [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox)
    * *Uso:* Implementar narración local rápida con control de prosodia.

### 🎧 Salida y Metadatos
* **Optimización para Audiobookshelf:** [p0n1/epub_to_audiobook](https://github.com/p0n1/epub_to_audiobook)
    * *Uso:* Copiar el etiquetado de capítulos y metadatos M4B/MP3.