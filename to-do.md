# 📋 TO-DO: Refactorización a Arquitectura de Engines

## ✅ Completado

### Fase 1: Estructura Base
- [x] Crear carpeta `audiobook_generator/engines/`
- [x] Crear `__init__.py` para el módulo engines
- [x] Crear `base_engine.py` con clase abstracta `BaseAudioEngine`
- [x] Definir interfaz `generate(text, voice, settings)` y métodos auxiliares

### Fase 2: Implementación Edge-TTS
- [x] Crear `engines/edge_engine.py`
- [x] Implementar lógica de Edge-TTS basada en repo p0n1
- [x] Aplicar lazy loading (imports de `edge_tts` y `pydub` dentro de métodos)
- [x] Agregar manejo de errores con reintentos (MAX_RETRIES=12)
- [x] Implementar división de texto en chunks
- [x] Agregar soporte async con `asyncio`

## 🚧 En Progreso

### Fase 3: Integración con Sistema Existente
- [x] Crear adapter/bridge entre `EdgeEngine` y `BaseTTSProvider`
- [x] Modificar `base_tts_provider.py` para registrar `TTS_ENGINE`
- [x] Actualizar factory `get_tts_provider()` para soportar el nuevo engine
- [x] Crear documentación completa en `README_ENGINES.md`
- [ ] Actualizar `web_ui.py` para incluir opciones de Engine (opcional)

## 📝 Pendiente

### Fase 4: Testing y Validación
- [ ] Crear tests unitarios para `BaseAudioEngine`
- [ ] Crear tests para `EdgeEngine`
- [ ] Probar conversión end-to-end con EdgeEngine
- [ ] Verificar que lazy loading funciona correctamente
- [ ] Validar manejo de errores y reintentos

### Fase 5: Nuevos Engines (Futuro)
- [ ] Implementar `F5TTSEngine` (modelo F5-TTS local)
- [ ] Implementar `VibeVoiceEngine` (calidad superior con finetuning)
- [ ] Implementar `ChatterboxEngine` (velocidad local)
- [ ] Crear factory pattern para selección automática de engine

### Fase 6: Optimizaciones
- [ ] Implementar caché de audio generado
- [ ] Agregar soporte para batch processing
- [ ] Optimizar división de texto (usar NLP para mejores cortes)
- [ ] Agregar métricas de performance

### Fase 7: Documentación
- [ ] Documentar API de `BaseAudioEngine`
- [ ] Crear guía de implementación para nuevos engines
- [ ] Documentar proceso de lazy loading
- [ ] Crear ejemplos de uso

## 💡 Notas Importantes

### Lazy Loading Implementado
```python
# ✅ CORRECTO: Imports dentro del método
def generate(self, text, output_file, ...):
    import edge_tts  # Carga solo cuando se necesita
    from pydub import AudioSegment
    # ...

# ❌ INCORRECTO: Import global
import edge_tts  # Se carga al inicio (pesado)
```

### Voces Recomendadas de Perú
- `es-PE-AlexNeural` (masculino)
- `es-PE-CamilaNeural` (femenino)

### Arquitectura Actual
```
audiobook_generator/
├── engines/              # ✅ NUEVO
│   ├── __init__.py
│   ├── base_engine.py   # Interfaz abstracta
│   └── edge_engine.py   # Implementación Edge-TTS
├── tts_providers/       # Existente (legacy)
│   ├── base_tts_provider.py
│   ├── edge_tts_provider.py
│   └── ...
└── core/
    └── audiobook_generator.py
```

### Próximos Pasos Críticos
1. **Crear Bridge**: Conectar nueva arquitectura con sistema existente
2. **Migración Gradual**: Mantener compatibilidad con código legacy
3. **Testing**: Validar que todo funciona antes de eliminar código viejo

## 🎯 Objetivo Final
Sistema modular donde agregar nuevos motores TTS sea tan simple como:
1. Crear clase que hereda de `BaseAudioEngine`
2. Implementar 5 métodos abstractos
3. Registrar en factory
4. ¡Listo!
