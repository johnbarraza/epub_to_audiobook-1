# 🎙️ Engine Architecture Documentation

## Overview

This project now supports a modular **Engine Architecture** that separates TTS (Text-to-Speech) logic from the main audiobook generation pipeline. This allows for easy integration of new TTS engines without modifying core code.

## Architecture

```
audiobook_generator/
├── engines/                      # ✨ NEW: Modular TTS engines
│   ├── __init__.py
│   ├── base_engine.py           # Abstract interface
│   └── edge_engine.py           # Edge-TTS implementation
├── tts_providers/               # Existing providers (for compatibility)
│   ├── engine_tts_provider.py  # Bridge/Adapter
│   └── ...
└── core/
    └── audiobook_generator.py   # Main orchestrator
```

## Using the New Engine System

### Via CLI

```bash
python main.py input.epub output/ --tts engine
```

The `--tts engine` option activates the new engine-based provider, which defaults to **EdgeEngine** (free, high-quality TTS).

### Via Code

```python
from audiobook_generator.engines.edge_engine import EdgeEngine

# Create engine with custom settings
engine = EdgeEngine({
    'voice': 'es-PE-AlexNeural',  # Voz de Perú
    'rate': '+10%',                # 10% más rápido
    'pitch': '+5Hz',               # Tono ligeramente más alto
    'output_format': 'mp3'
})

# Generate audio
engine.generate(
    text="Hola, esto es una prueba.",
    output_file="output.mp3",
    voice='es-PE-CamilaNeural'  # Sobrescribe la voz
)
```

## Key Features

### 🚀 Lazy Loading

All heavy dependencies (`edge_tts`, `pydub`, `torch`, etc.) are imported **inside methods**, not at module level. This keeps startup fast.

```python
# ✅ CORRECT: Lazy loading
def generate(self, text, output_file, ...):
    import edge_tts  # Loaded only when needed
    from pydub import AudioSegment
    # ...

# ❌ INCORRECT: Global import (slow startup)
import edge_tts  # Loaded at module initialization
```

### 🔌 Adapter Pattern

The `EngineTTSProvider` acts as a bridge between:
- **New**: `BaseAudioEngine` interface
- **Existing**: `BaseTTSProvider` interface

This ensures backward compatibility while enabling the new architecture.

### 🌍 Multilingual Support

EdgeEngine supports 100+ voices in multiple languages:

```python
from audiobook_generator.engines.edge_engine import get_default_edge_voices

voices = get_default_edge_voices()
print(voices['es-PE'])  # es-PE-AlexNeural (Voz de Perú)
```

## Creating a New Engine

### Step 1: Implement BaseAudioEngine

```python
# audiobook_generator/engines/my_engine.py

from audiobook_generator.engines.base_engine import BaseAudioEngine

class MyCustomEngine(BaseAudioEngine):
    def generate(self, text, output_file, voice=None, settings=None):
        # Lazy import
        import my_tts_library
        
        # Your TTS logic here
        audio = my_tts_library.synthesize(text, voice)
        audio.save(output_file)
        
        return Path(output_file)
    
    def get_available_voices(self):
        return ['voice1', 'voice2', 'voice3']
    
    def estimate_cost(self, character_count):
        return 0.0  # Free or calculate based on your pricing
    
    def get_output_format(self):
        return 'wav'  # or 'mp3', etc.
```

### Step 2: Register in EngineTTSProvider (Optional)

If you want CLI support, modify `engine_tts_provider.py`:

```python
from audiobook_generator.engines.my_engine import MyCustomEngine

# In __init__:
if engine_type == 'my_custom':
    engine = MyCustomEngine(engine_config)
```

### Step 3: Use It

```python
from audiobook_generator.engines.my_engine import MyCustomEngine

engine = MyCustomEngine()
engine.generate("Hello world", "output.wav")
```

## Available Engines

| Engine | Status | Cost | Quality | Speed | Notes |
|--------|--------|------|---------|-------|-------|
| **EdgeEngine** | ✅ Ready | Free | High | Fast | Microsoft Edge TTS (default) |
| F5-TTS | 🚧 Planned | Free | Very High | Slow | Local, requires GPU |
| VibeVoice | 🚧 Planned | Free | Premium | Slow | Emotional finetuning |
| Chatterbox | 🚧 Planned | Free | Medium | Very Fast | Local, CPU-optimized |

## Migration Guide

### From Old Provider System

**Before** (using old `edge_tts_provider.py`):
```bash
python main.py input.epub output/ --tts edge
```

**After** (using new engine system):
```bash
python main.py input.epub output/ --tts engine
```

Both work! The old system is still supported for backward compatibility.

## Lazy Loading Best Practices

### ✅ DO

```python
def generate(self, text, output_file, ...):
    # Import inside method
    import torch
    from transformers import AutoModel
    
    model = AutoModel.from_pretrained(...)
    # Use model
```

### ❌ DON'T

```python
# This loads at module initialization (SLOW!)
import torch
from transformers import AutoModel

class MyEngine(BaseAudioEngine):
    def __init__(self):
        self.model = AutoModel.from_pretrained(...)  # TOO EARLY!
```

## Performance Tips

1. **Chunk Text Intelligently**: Split on sentence boundaries, not arbitrary lengths
2. **Reuse Engines**: Create engine once, call `generate()` multiple times
3. **Async When Possible**: Use `asyncio` for network-based engines
4. **Cache Models**: Load heavy models once and reuse

## Troubleshooting

### Import Errors

If you see `ModuleNotFoundError: No module named 'edge_tts'`:

```bash
pip install edge-tts pydub
```

### Audio Quality Issues

EdgeEngine uses 48kbps MP3 by default. For better quality:

```python
engine = EdgeEngine({'output_format': 'wav'})  # Lossless
```

### Voice Not Found

List available voices:

```python
from audiobook_generator.engines.edge_engine import EdgeEngine

engine = EdgeEngine()
voices = engine.get_available_voices()
print(voices)
```

## Contributing

To add a new engine:

1. Fork the repo
2. Create `audiobook_generator/engines/your_engine.py`
3. Implement `BaseAudioEngine` interface
4. Add tests
5. Update this README
6. Submit PR

## License

Same as parent project (see main README.md)
