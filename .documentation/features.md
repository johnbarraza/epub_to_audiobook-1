# 📚 Super-Ebook-to-Audiobook (Modular Edition)

Versión mejorada y optimizada del motor de DrewThomasson (https://github.com/DrewThomasson/ebook2audiobook) con soporte multi-modelo y optimización para Español.

## 🏗️ Arquitectura del Sistema
El sistema se divide en tres capas para optimizar el uso de recursos (RAM/VRAM):


1. **Capa de Interfaz (Gradio):** Selector de modo (Light/Heavy) y carga de archivos.
2. **Orquestador (Lazy Loader):** Detecta el modelo elegido y solo carga los binarios necesarios.
3. **Motores de Inferencia:**
   - **Modo Ultra-Light:** Edge TTS (Sin uso de GPU, acentos regionales de Perú, MX, ES).
   - **Modo Balanced:** Chatterbox / Kokoro (Baja VRAM, alta velocidad).
   - **Modo High-Fidelity:** XTTSv2 (Clonación de voz) y F5-TTS (Flujo de audio natural).

## 🚀 Funcionalidades Clave

### 1. Motor de Decisión de Hardware
- **Detección Automática:** El sistema analiza la VRAM disponible antes de permitir modelos "Heavy". y en caso el usuario quiero forzar, se le permite pero se le advierte que puede fallar.
- **Fallback:** Si F5-TTS falla por falta de memoria, ofrece cambiar automáticamente a Edge TTS para no perder el progreso del libro.

### 2. Optimización para Español (Spanish Focus)
- **Normalización Prosódica:** Limpieza de texto específica para evitar que la IA lea "URL", "ISBN" o metadatos de los libros.
- **Detección de Acento:** Pre-configuración de voces de Microsoft Edge para acentos latinos específicos.
- **Finetuning Integration:** Soporte para cargar pesos entrenados en el repo de VibeVoice-finetuning.

### 3. Gestión de Libros Largos
- **Chunking Inteligente:** División de texto basada en párrafos y capítulos reales (extraídos por Calibre), no solo por conteo de palabras.
- **Audio Merging:** Unión de capítulos con metadatos ID3 completos para compatibilidad con **Audiobookshelf**.

## 🛠️ Roadmap de Implementación
- [ ] **Fase 1:** Refactorizar `lib/models.py` de DrewThomasson para usar Clases de Proveedores.
- [ ] **Fase 2:** Integrar `edge-tts` como motor base de respaldo.
- [ ] **Fase 3:** Portar la lógica de inferencia de `quantumlump` para F5-TTS.
- [ ] **Fase 4:** Implementar el "Memory Purge" entre conversiones.
- [ ] **Fase 5:** Añadir soporte para modelos VibeVoice personalizados.