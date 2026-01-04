"""
Edge-TTS Engine Implementation.

This engine uses Microsoft Edge's TTS service for free, high-quality text-to-speech.
Based on the implementation from: https://github.com/p0n1/epub_to_audiobook

Features:
- Free to use (no API key required)
- High-quality neural voices
- Multiple languages and accents
- Lazy loading of dependencies
"""

import asyncio
import io
import logging
from pathlib import Path
from time import sleep
from typing import Any, Dict, List, Optional

from audiobook_generator.engines.base_engine import BaseAudioEngine

logger = logging.getLogger(__name__)

# Maximum retries for network errors
MAX_RETRIES = 12


class EdgeEngine(BaseAudioEngine):
    """
    Edge-TTS engine implementation using Microsoft Edge neural voices.
    
    This engine uses lazy loading - heavy dependencies are imported only when needed.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize Edge-TTS engine.
        
        Config options:
            - voice: Voice name (default: en-US-GuyNeural)
            - rate: Speaking rate, e.g., '+0%' (default: '+0%')
            - volume: Volume level, e.g., '+0%' (default: '+0%')
            - pitch: Pitch adjustment, e.g., '+0Hz' (default: '+0Hz')
            - output_format: Output format (default: 'mp3')
            - proxy: Optional proxy server URL
        """
        super().__init__(config)
        
        # Set defaults
        self.voice = self.config.get('voice', 'en-US-GuyNeural')
        self.rate = self.config.get('rate', '+0%')
        self.volume = self.config.get('volume', '+0%')
        self.pitch = self.config.get('pitch', '+0Hz')
        self.output_format = self.config.get('output_format', 'mp3')
        self.proxy = self.config.get('proxy', None)
        
        logger.info(f"EdgeEngine initialized with voice: {self.voice}")
    
    def generate(
        self,
        text: str,
        output_file: str,
        voice: Optional[str] = None,
        settings: Optional[Dict[str, Any]] = None
    ) -> Path:
        """
        Generate audio from text using Edge-TTS.
        
        Args:
            text: Text to convert to speech
            output_file: Path to save the audio file
            voice: Optional voice override
            settings: Optional settings override
            
        Returns:
            Path to the generated audio file
        """
        # Lazy import - only load when generate is called
        import edge_tts
        from pydub import AudioSegment
        
        # Override voice if provided
        effective_voice = voice or self.voice
        effective_settings = settings or {}
        
        # Get settings with defaults
        rate = effective_settings.get('rate', self.rate)
        volume = effective_settings.get('volume', self.volume)
        pitch = effective_settings.get('pitch', self.pitch)
        proxy = effective_settings.get('proxy', self.proxy)
        
        logger.info(f"Generating audio for {len(text)} characters with voice {effective_voice}")
        
        # Split text into chunks if needed
        chunks = self._split_text_for_edge_tts(text)
        logger.debug(f"Split text into {len(chunks)} chunks")
        
        # Generate audio for each chunk
        audio_segments = []
        for i, chunk in enumerate(chunks, 1):
            logger.debug(f"Processing chunk {i}/{len(chunks)}")
            
            for retry in range(MAX_RETRIES):
                try:
                    # Create Edge TTS communicate object
                    communicate = edge_tts.Communicate(
                        text=chunk,
                        voice=effective_voice,
                        rate=rate,
                        volume=volume,
                        pitch=pitch,
                        proxy=proxy
                    )
                    
                    # Generate audio asynchronously
                    audio_data = asyncio.run(self._generate_chunk(communicate))
                    
                    # Convert to AudioSegment
                    audio_segment = AudioSegment.from_mp3(io.BytesIO(audio_data))
                    audio_segments.append(audio_segment)
                    
                    break  # Success
                    
                except Exception as e:
                    logger.warning(
                        f"Error generating chunk {i} (attempt {retry + 1}/{MAX_RETRIES}): {e}"
                    )
                    if retry < MAX_RETRIES - 1:
                        sleep_time = 2 ** retry
                        logger.info(f"Retrying in {sleep_time} seconds...")
                        sleep(sleep_time)
                    else:
                        raise RuntimeError(
                            f"Failed to generate chunk {i} after {MAX_RETRIES} attempts"
                        ) from e
        
        # Combine all audio segments
        logger.debug("Combining audio segments")
        combined = AudioSegment.empty()
        for segment in audio_segments:
            combined += segment
        
        # Export to file
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Exporting audio to {output_path}")
        combined.export(
            str(output_path),
            format=self.output_format,
            bitrate="48k"  # Match Edge-TTS quality
        )
        
        logger.info(f"✅ Audio generated successfully: {output_path}")
        return output_path
    
    async def _generate_chunk(self, communicate) -> bytes:
        """
        Generate audio data for a single chunk asynchronously.
        
        Args:
            communicate: Edge-TTS Communicate object
            
        Returns:
            Audio data as bytes
        """
        audio_buffer = io.BytesIO()
        
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_buffer.write(chunk["data"])
        
        audio_buffer.seek(0)
        return audio_buffer.read()
    
    def _split_text_for_edge_tts(self, text: str, max_chars: int = 3000) -> List[str]:
        """
        Split text into chunks suitable for Edge-TTS.
        
        Edge-TTS has a limit on text length, so we split on sentence boundaries.
        
        Args:
            text: Text to split
            max_chars: Maximum characters per chunk
            
        Returns:
            List of text chunks
        """
        if len(text) <= max_chars:
            return [text]
        
        chunks = []
        current_chunk = ""
        
        # Split on sentence boundaries
        sentences = text.replace('. ', '.|').replace('! ', '!|').replace('? ', '?|').split('|')
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) <= max_chars:
                current_chunk += sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = sentence
        
        if current_chunk:
            chunks.append(current_chunk)
        
        return chunks
    
    def get_available_voices(self) -> List[str]:
        """
        Get list of available Edge-TTS voices.
        
        Returns:
            List of voice identifiers
        """
        # Lazy import
        import edge_tts
        
        # Get voices asynchronously
        voices = asyncio.run(edge_tts.list_voices())
        return [voice["ShortName"] for voice in voices]
    
    def estimate_cost(self, character_count: int) -> float:
        """
        Estimate cost for Edge-TTS (always free).
        
        Args:
            character_count: Number of characters
            
        Returns:
            0.0 (Edge-TTS is free)
        """
        return 0.0
    
    def get_output_format(self) -> str:
        """
        Get output format for Edge-TTS.
        
        Returns:
            'mp3'
        """
        return self.output_format
    
    def get_max_chunk_size(self) -> int:
        """
        Get maximum chunk size for Edge-TTS.
        
        Returns:
            3000 characters (conservative limit)
        """
        return 3000
    
    def supports_streaming(self) -> bool:
        """
        Check if streaming is supported.
        
        Returns:
            True (Edge-TTS supports streaming)
        """
        return True
    
    def _validate_config(self) -> None:
        """Validate Edge-TTS configuration."""
        # Edge-TTS doesn't require API keys, so minimal validation
        if self.output_format not in ['mp3']:
            logger.warning(
                f"Output format '{self.output_format}' may not be supported. "
                "Edge-TTS primarily supports MP3."
            )


def get_default_edge_voices() -> Dict[str, str]:
    """
    Get a curated list of high-quality Edge-TTS voices.
    
    Returns:
        Dictionary mapping language codes to recommended voice names
    """
    return {
        'en-US': 'en-US-GuyNeural',
        'en-GB': 'en-GB-RyanNeural',
        'es-ES': 'es-ES-AlvaroNeural',
        'es-MX': 'es-MX-JorgeNeural',
        'es-PE': 'es-PE-AlexNeural',  # Español de Perú
        'fr-FR': 'fr-FR-HenriNeural',
        'de-DE': 'de-DE-ConradNeural',
        'it-IT': 'it-IT-DiegoNeural',
        'pt-BR': 'pt-BR-AntonioNeural',
        'zh-CN': 'zh-CN-YunxiNeural',
        'ja-JP': 'ja-JP-KeitaNeural',
    }
