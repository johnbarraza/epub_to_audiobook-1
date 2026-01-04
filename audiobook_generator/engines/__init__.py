"""
Audio Engine Module for EPUB to Audiobook Converter.

This module provides a modular architecture for different TTS engines.
All engines implement lazy loading to avoid importing heavy dependencies at startup.
"""

from audiobook_generator.engines.base_engine import BaseAudioEngine

__all__ = ['BaseAudioEngine']
