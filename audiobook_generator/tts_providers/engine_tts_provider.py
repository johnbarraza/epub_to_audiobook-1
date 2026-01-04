"""
Engine-based TTS Provider Adapter.

This module provides a bridge between the new Engine architecture
and the existing BaseTTSProvider interface, allowing seamless integration.
"""

import logging
from typing import Optional

from audiobook_generator.config.general_config import GeneralConfig
from audiobook_generator.core.audio_tags import AudioTags
from audiobook_generator.engines.base_engine import BaseAudioEngine
from audiobook_generator.engines.edge_engine import EdgeEngine
from audiobook_generator.tts_providers.base_tts_provider import BaseTTSProvider
from audiobook_generator.utils.utils import set_audio_tags

logger = logging.getLogger(__name__)


class EngineTTSProvider(BaseTTSProvider):
    """
    Adapter that wraps a BaseAudioEngine to work with the existing TTS provider interface.
    
    This allows the new engine architecture to integrate seamlessly with
    the existing audiobook generation pipeline.
    """
    
    def __init__(self, config: GeneralConfig, engine: Optional[BaseAudioEngine] = None):
        """
        Initialize the engine-based TTS provider.
        
        Args:
            config: General configuration
            engine: Audio engine instance (defaults to EdgeEngine if not provided)
        """
        # Default to EdgeEngine if no engine provided
        if engine is None:
            engine_config = {
                'voice': config.voice_name,
                'rate': getattr(config, 'voice_rate', '+0%'),
                'volume': getattr(config, 'voice_volume', '+0%'),
                'pitch': getattr(config, 'voice_pitch', '+0Hz'),
                'output_format': config.output_format or 'mp3',
                'proxy': getattr(config, 'proxy', None),
            }
            engine = EdgeEngine(engine_config)
            logger.info("EngineTTSProvider initialized with EdgeEngine")
        
        self.engine = engine
        super().__init__(config)
    
    def validate_config(self):
        """Validate configuration (delegated to engine)."""
        # Engine validation happens in engine constructor
        logger.debug(f"Config validated for {self.engine.__class__.__name__}")
    
    def text_to_speech(
        self,
        text: str,
        output_file: str,
        audio_tags: AudioTags
    ):
        """
        Convert text to speech using the underlying engine.
        
        Args:
            text: Text to convert
            output_file: Output file path
            audio_tags: Audio metadata tags
        """
        logger.info(f"Converting text to speech using {self.engine.__class__.__name__}")
        
        # Generate audio using engine
        generated_file = self.engine.generate(
            text=text,
            output_file=output_file,
            voice=self.config.voice_name
        )
        
        # Apply audio tags
        set_audio_tags(str(generated_file), audio_tags)
        
        logger.info(f"✅ Audio generated and tagged: {generated_file}")
    
    def estimate_cost(self, total_chars: int) -> float:
        """
        Estimate cost for text-to-speech conversion.
        
        Args:
            total_chars: Total character count
            
        Returns:
            Estimated cost in USD
        """
        cost = self.engine.estimate_cost(total_chars)
        logger.debug(f"Estimated cost for {total_chars} chars: ${cost:.2f}")
        return cost
    
    def get_break_string(self) -> str:
        """
        Get the break string used to separate paragraphs.
        
        Returns:
            Break string
        """
        # Use a standard break string that engines can handle
        return " @BRK#"
    
    def get_output_file_extension(self) -> str:
        """
        Get the output file extension.
        
        Returns:
            File extension without dot
        """
        return self.engine.get_output_format()
