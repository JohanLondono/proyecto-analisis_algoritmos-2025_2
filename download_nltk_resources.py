"""
Script para descargar los recursos de NLTK necesarios para el análisis de texto.
"""

import nltk
import sys

def download_nltk_resources():
    """Descarga todos los recursos de NLTK necesarios para la aplicación."""
    resources = [
        'punkt',      # Necesario para tokenización de palabras y frases
        'stopwords',  # Palabras comunes para filtrar
        'wordnet',    # Base de datos léxica para lematización
        'averaged_perceptron_tagger'  # Para etiquetado POS (puede ser necesario para colocaciones)
    ]
    
    print("=== Descargando recursos de NLTK ===")
    
    for resource in resources:
        print(f"Descargando '{resource}'...")
        try:
            nltk.download(resource, quiet=False)
            print(f"✓ '{resource}' descargado correctamente")
        except Exception as e:
            print(f"❌ Error al descargar '{resource}': {e}")
            return False
    
    print("\n¡Todos los recursos de NLTK han sido descargados correctamente!")
    print("Ahora puede ejecutar el análisis de frecuencia de palabras.")
    return True

if __name__ == "__main__":
    print("Este script descargará los recursos de NLTK necesarios para el análisis de texto.")
    
    try:
        success = download_nltk_resources()
        if success:
            sys.exit(0)
        else:
            print("Algunos recursos no pudieron ser descargados. Revise los errores e inténtelo de nuevo.")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError inesperado: {e}")
        sys.exit(1)
