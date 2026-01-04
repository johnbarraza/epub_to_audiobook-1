"""
Quick example demonstrating the new Engine architecture.

This script shows how to use the new EdgeEngine directly or through
the provider system.
"""

import logging
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

logging.basicConfig(level=logging.INFO)


def example_direct_engine_usage():
    """Example 1: Using EdgeEngine directly without provider layer."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Using EdgeEngine Directly")
    print("="*60)
    
    from audiobook_generator.engines.edge_engine import EdgeEngine, get_default_edge_voices
    
    # Show available voices
    default_voices = get_default_edge_voices()
    print(f"\n📢 Voz recomendada para Perú: {default_voices['es-PE']}")
    
    # Create engine with Spanish (Peru) voice
    engine = EdgeEngine({
        'voice': 'es-PE-AlexNeural',
        'rate': '+5%',  # Slightly faster
        'output_format': 'mp3'
    })
    
    # Check engine capabilities
    print(f"\n Engine: {engine.__class__.__name__}")
    print(f"📁 Output format: {engine.get_output_format()}")
    print(f"📝 Max chunk size: {engine.get_max_chunk_size()} characters")
    print(f"💰 Cost estimate for 1000 chars: ${engine.estimate_cost(1000):.2f}")
    print(f"🌊 Supports streaming: {engine.supports_streaming()}")


def example_provider_integration():
    """Example 2: Using EdgeEngine through EngineTTSProvider."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Using Engine via Provider System")
    print("="*60)
    
    from audiobook_generator.config.general_config import GeneralConfig
    from audiobook_generator.tts_providers.base_tts_provider import get_tts_provider
    
    # Create a mock args object
    class MockArgs:
        tts = "engine"
        voice_name = "es-MX-JorgeNeural"  # Spanish (Mexico)
        output_format = "mp3"
        voice_rate = "+0%"
        voice_volume = "+0%"
        voice_pitch = "+0Hz"
        proxy = None
        # Add other required attributes with defaults
        input_file = ""
        output_folder = ""
        log = "INFO"
        preview = False
        output_text = False
        no_prompt = True
        language = "es-MX"
        newline_mode = "double"
        title_mode = "auto"
        chapter_start = 1
        chapter_end = -1
        remove_endnotes = False
        remove_reference_numbers = False
        search_and_replace_file = ""
        worker_count = 1
        use_pydub_merge = False
        model_name = None
        speed = 1.0
        instructions = None
        break_duration = "1250"
        log_file = None
    
    # Create config and provider
    config = GeneralConfig(MockArgs())
    provider = get_tts_provider(config)
    
    print(f"\n🔌 Provider: {provider.__class__.__name__}")
    print(f"🎙️ Engine: {provider.engine.__class__.__name__}")
    print(f"🗣️ Voice: {provider.config.voice_name}")
    print(f"💰 Cost for 5000 chars: ${provider.estimate_cost(5000):.2f}")


def show_architecture():
    """Show the architecture structure."""
    print("\n" + "="*60)
    print("ARCHITECTURE OVERVIEW")
    print("="*60)
    
    architecture = """
    
📁 audiobook_generator/
│
├── 🆕 engines/              (New modular engine system)
│   ├── __init__.py
│   ├── base_engine.py      → Abstract interface
│   └── edge_engine.py      → Edge-TTS implementation (lazy loading)
│
├── tts_providers/           (Existing provider system)
│   ├── base_tts_provider.py → Updated with TTS_ENGINE
│   ├── engine_tts_provider.py → 🔌 Bridge/Adapter
│   ├── edge_tts_provider.py → Legacy Edge provider
│   └── ...
│
└── core/
    └── audiobook_generator.py → Orchestrator (unchanged)

🔄 Flow:
  User → main.py → get_tts_provider() → EngineTTSProvider → EdgeEngine
  
✨ Key Features:
  • Lazy Loading: Heavy imports only when needed
  • Adapter Pattern: Seamless integration with existing code
  • Extensible: Add new engines by implementing BaseAudioEngine
    """
    
    print(architecture)


def show_usage_guide():
    """Show usage examples."""
    print("\n" + "="*60)
    print("USAGE GUIDE")
    print("="*60)
    
    usage = """
    
🚀 Via CLI:
    
    # Use new engine system (defaults to EdgeEngine)
    python main.py book.epub output/ --tts engine
    
    # With custom voice (Spanish Peru)
    python main.py book.epub output/ --tts engine --voice_name es-PE-AlexNeural
    
    # Old system still works for compatibility
    python main.py book.epub output/ --tts edge

📝 Via Code:

    from audiobook_generator.engines.edge_engine import EdgeEngine
    
    engine = EdgeEngine({'voice': 'es-PE-CamilaNeural'})
    engine.generate(
        text="Tu texto aquí",
        output_file="output.mp3"
    )

🎯 Adding New Engines:

    1. Create: audiobook_generator/engines/my_engine.py
    2. Inherit from BaseAudioEngine
    3. Implement 5 abstract methods
    4. Done! Use via Python API
    
    (See README_ENGINES.md for details)
    """
    
    print(usage)


if __name__ == "__main__":
    print("\n🎉 EDGE ENGINE ARCHITECTURE - INTEGRATION SUCCESSFUL!\n")
    
    try:
        # Run examples
        show_architecture()
        show_usage_guide()
        example_direct_engine_usage()
        example_provider_integration()
        
        print("\n" + "="*60)
        print("✅ ALL EXAMPLES COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("\n💡 Next steps:")
        print("   1. Install dependencies: pip install edge-tts pydub")
        print("   2. Try: python main.py book.epub output/ --tts engine")
        print("   3. Read: README_ENGINES.md for full documentation")
        print("   4. Add new engines following the BaseAudioEngine interface")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
