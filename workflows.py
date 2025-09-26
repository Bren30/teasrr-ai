# workflows.py
import json
import google.generativeai as genai
from google.generativeai.types import GenerationConfig
from prompts import PROMPT_MARKETING_STRATEGIST, PROMPT_LEAD_SCREENWRITER


# --- Use an official, recommended model name for reliability ---
MODEL_NAME = "gemini-2.5-flash-lite"


def run_strategist_workflow(client_prompt: str, video_duration: int) -> dict | None:
    """
    Ejecuta el Flujo 1: Toma la entrada del cliente y devuelve un Creative Brief estructurado.
    """
    print("\n--- 🚀 Ejecutando Flujo 1: Estratega de Marketing ---")
    try:
        # 1. Definir el esquema JSON deseado para el Creative Brief.
        # Este diccionario describe la estructura que le pedimos a la IA que genere.
        creative_brief_schema = {
          "business_objective": "A concise sentence defining the primary commercial goal of the ad.",
          "viewer_profile": {
            "description": "A 1-2 sentence summary of the archetype of the person watching the ad.",
            "pain_points": [
              "A list of 2-3 specific frustrations the person watching the ad experiences."
            ],
            "desires": [
              "A list of 2-3 intrinsic goals or feelings the person watching the ad aspires to achieve."
            ]
          },
          "core_message": "The single, powerful takeaway for the ad.",
          "emotional_tone": "Describe the primary emotion the ad should evoke in the person watching the ad, using 2-3 adjectives.",
          "narrative_arc": {
            "problem": "A brief description of the initial challenge of the person watching the ad.",
            "solution": "How the product is introduced as the solution.",
            "outcome": "The transformed, positive state of the person watching the ad after using the product."
          },
          "key_visuals": [
            "A list of essential product or brand visual elements that MUST be shown."
          ],
          "call_to_action": "The clear, direct action we want the person watching the ad to take."
        }

        # --- FINAL FIX: Use the official model name ---
        model = genai.GenerativeModel(MODEL_NAME)
        generation_config = GenerationConfig(response_mime_type="application/json")
        
        full_prompt = PROMPT_MARKETING_STRATEGIST.format(
            CLIENT_PROMPT=client_prompt,
            VIDEO_DURATION_SECONDS=video_duration,
            json_schema=json.dumps(creative_brief_schema, indent=2)
        )
        
        response = model.generate_content(full_prompt, generation_config=generation_config)
        creative_brief = json.loads(response.text)
        
        creative_brief['production_specs'] = {
            'video_duration_seconds': video_duration,
            'scene_count': video_duration // 8
        }

        print("--- ✅ Flujo 1 Completo. Creative Brief Generado. ---")
        return creative_brief
    except Exception as e:
        print(f"--- ❌ ERROR en Flujo 1: {e} ---")
        import traceback
        traceback.print_exc()
        return None


def run_screenwriter_workflow(creative_brief: dict) -> dict | None:
    """
    Ejecuta el Flujo 2: Toma el Creative Brief y devuelve el guion final (Director's Blueprint).
    """
    print("\n--- 🚀 Ejecutando Flujo 2: Guionista Principal ---")
    try:
        # 1. Definir el esquema JSON deseado para el Director's Blueprint.
        # Esto le dice a la IA exactamente cómo formatear la salida del guion.
        director_blueprint_schema = {
            "scenes": [
                {
                    "scene_number": "integer",
                    "dialogue": "The exact words to be spoken in the scene. The text must be brief enough to be delivered clearly in 8 seconds. This field must contain the final text, not a description.",
                    "actor_direction": "A brief, evocative instruction for the actor or speaker on how to deliver the line (e.g., 'With a soft, knowing smile', 'In a warm, confident tone').",
                    "visual_description": "A highly detailed, cinematic prompt for a text-to-video AI. Include camera angles, lighting, action, and style keywords."
                }
            ]
        }

        # --- FINAL FIX: Use the official model name ---
        model = genai.GenerativeModel(MODEL_NAME)
        generation_config = GenerationConfig(response_mime_type="application/json")
        
        brief_as_json_string = json.dumps(creative_brief, indent=2)

        full_prompt = PROMPT_LEAD_SCREENWRITER.format(
            CREATIVE_BRIEF_JSON=brief_as_json_string,
            json_schema=json.dumps(director_blueprint_schema, indent=2)
        )

        response = model.generate_content(full_prompt, generation_config=generation_config)
        final_script = json.loads(response.text)
        
        print("--- ✅ Flujo 2 Completo. Director's Blueprint Generado. ---")
        return final_script
    except Exception as e:
        print(f"--- ❌ ERROR en Flujo 2: {e} ---")
        import traceback
        traceback.print_exc()
        return None