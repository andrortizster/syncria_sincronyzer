"""
Módulo de configuración centralizada para la aplicación.
Carga configuraciones desde un archivo JSON.
"""

import json
import os
from pathlib import Path

class Config:
    
    def __init__(self, config_file: str = None):
        if config_file is None:
            # Usa la ruta del directorio raíz del proyecto
            config_file = os.path.join(os.path.dirname(__file__), 'config.json')
        
        self.config_file = config_file
        self.data = self._load_config()
    
    def _load_config(self) -> dict:

        if not os.path.exists(self.config_file):
            raise FileNotFoundError(f"Archivo de configuración no encontrado: {self.config_file}")
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Error al parsear JSON en {self.config_file}: {e}")
    
    def get(self, key: str, default=None):

        keys = key.split('.')
        value = self.data
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def get_section(self, section: str) -> dict:

        return self.data.get(section, {})
    
    def reload(self):
        self.data = self._load_config()
    
    def __repr__(self):
        return f"Config(file='{self.config_file}')"


# Instancia global de configuración
config = Config()
