# main.py
import os
import json
from pprint import pprint
import google.generativeai as genai
from dotenv import load_dotenv


# Importa las funciones de workflow desde el archivo workflows.py
from workflows import run_strategist_workflow, run_screenwriter_workflow

def configure_api():
    """Carga las variables de entorno y configura la API de Gemini."""
    load_dotenv()
    # Actualizado para usar el nombre de tu variable de entorno: EXPRESS_API_KEY
    api_key = os.getenv("EXPRESS_API_KEY")
    if not api_key:
        raise ValueError("Error: EXPRESS_API_KEY no encontrada. Por favor, revisa tu archivo .env.")
    genai.configure(api_key=api_key)
    print("API configurada exitosamente.")

# --- EJECUCIÓN PRINCIPAL ---
if __name__ == "__main__":
    # 1. Configurar la API (carga la clave de forma segura desde .env)
    try:
        configure_api()
    except ValueError as e:
        print(e)
        exit() # Detiene la ejecución si la API no se puede configurar

    # 2. Definir la Solicitud del Cliente
    client_input_prompt = "We want a dynamic video that shows how BCP makes people's financial lives easier. The focus should be on digital products, such as mobile banking and quick transfers. It shows real people using these tools in everyday situations, such as making payments, saving, or managing their finances from their cell phones. We want to convey trust, closeness, and ease. The tone should be modern and positive, highlighting the bank's innovation."
    video_duration_seconds = 24  # Opciones: 8, 16, 24, 32, 40

    # 3. Ejecutar Flujo 1
    creative_brief = run_strategist_workflow(
        client_prompt=client_input_prompt,
        video_duration=video_duration_seconds
    )
    
    # 4. Proceder al Flujo 2 solo si el Flujo 1 fue exitoso
    if creative_brief:
        print("\n--- 📝 Salida Intermedia: Creative Brief ---")
        pprint(creative_brief)

        final_script = run_screenwriter_workflow(creative_brief)
        
        if final_script:
            print("\n--- 🎬 Salida Final: Director's Blueprint ---")
            pprint(final_script)
            
