Role: Senior Python Developer & AI Audio Architect. Context: Refactoring ebook2audiobook into a modular, multi-engine platform. Core Principle: Use a Provider Pattern. The UI (Gradio) should be decoupled from the Inference Engines to allow "Lazy Loading" and prevent VRAM/RAM bloat.

Instructions:

    Lazy Imports: Never import heavy libraries (torch, TTS, f5_tts) at the top level. Move imports inside the run() method of each engine class.

    Modular Engines: Every engine (EdgeTTS, XTTSv2, F5-TTS, Chatterbox) must inherit from a base AudioEngine class with a standardized generate(text, voice, output_path) method.

    Memory Management: Implement a ResourceManager that clears VRAM (torch.cuda.empty_cache()) when switching between "Heavy" and "Light" models.

    Spanish First: Optimize text normalization for Spanish (handling tildes, double 'll', 'rr', and punctuation pauses).

    Architecture: Use the ebook2audiobook logic for PDF/EPUB parsing but move it to a TextProcessor utility class.