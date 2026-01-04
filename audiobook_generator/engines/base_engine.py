"""
Base Audio Engine - Abstract interface for TTS engines.

This module defines the contract that all TTS engines must implement.
Following the Strategy Pattern, each engine provides its own implementation
of text-to-speech generation.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pathlib import Path


class BaseAudioEngine(ABC):
    """
    Abstract base class for audio generation engines.
    
    All engines must implement the generate() method and provide
    metadata about their capabilities.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the audio engine.
        
        Args:
            config: Optional configuration dictionary for engine-specific settings
        """
        self.config = config or {}
        self._validate_config()
    
    @abstractmethod
    def generate(
        self,
        text: str,
        output_file: str,
        voice: Optional[str] = None,
        settings: Optional[Dict[str, Any]] = None
    ) -> Path:
        """
        Generate audio from text using this engine.
        
        Args:
            text: The text to convert to speech
            output_file: Path where the audio file should be saved
            voice: Voice identifier (engine-specific)
            settings: Additional engine-specific settings
            
        Returns:
            Path to the generated audio file
            
        Raises:
            NotImplementedError: Must be implemented by subclasses
        """
        raise NotImplementedError("Subclasses must implement generate()")
    
    @abstractmethod
    def get_available_voices(self) -> list[str]:
        """
        Get list of available voices for this engine.
        
        Returns:
            List of voice identifiers
        """
        raise NotImplementedError("Subclasses must implement get_available_voices()")
    
    @abstractmethod
    def estimate_cost(self, character_count: int) -> float:
        """
        Estimate the cost for generating audio from given character count.
        
        Args:
            character_count: Number of characters to process
            
        Returns:
            Estimated cost in USD (0.0 for free/local engines)
        """
        raise NotImplementedError("Subclasses must implement estimate_cost()")
    
    @abstractmethod
    def get_output_format(self) -> str:
        """
        Get the output audio format for this engine.
        
        Returns:
            File extension without dot (e.g., 'mp3', 'wav')
        """
        raise NotImplementedError("Subclasses must implement get_output_format()")
    
    def _validate_config(self) -> None:
        """
        Validate engine configuration.
        
        Override this method in subclasses to add specific validation.
        """
        pass
    
    def supports_streaming(self) -> bool:
        """
        Check if this engine supports streaming audio generation.
        
        Returns:
            True if streaming is supported, False otherwise
        """
        return False
    
    def get_max_chunk_size(self) -> int:
        """
        Get maximum text chunk size supported by this engine.
        
        Returns:
            Maximum characters per chunk (0 means no limit)
        """
        return 0
    
    def cleanup(self) -> None:
        """
        Cleanup resources used by the engine.
        
        Called when the engine is done processing.
        Override in subclasses if cleanup is needed.
        """
        pass
