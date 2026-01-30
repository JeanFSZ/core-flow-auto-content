import requests
import json
import re
from loguru import logger
from config.settings import OLLAMA_API_URL, OLLAMA_MODEL

class LLMClient:
    def __init__(self):
        self.api_url = OLLAMA_API_URL
        self.model = OLLAMA_MODEL

    def generate_script(self, topic: str) -> dict:
        """
        Generates a video script and image prompts for a given topic.
        Returns a dictionary with 'script' and 'image_prompts'.
        """
        
        system_prompt = (
            "You are a professional video scriptwriter for TikTok/Reels. "
            "Your output must be strict JSON. "
            "Do not include any preamble or markdown code blocks."
        )

        user_prompt = (
            f"Create a captivating 30-60 second video script about: '{topic}'.\n\n"
            "The output must be a JSON object with this exact schema:\n"
            "{\n"
            '  "title": "Video Title",\n'
            '  "script": [\n'
            '    {"segment": "Hook", "text": "...", "visual_prompt": "Detailed description for AI image generator"},\n'
            '    {"segment": "Body", "text": "...", "visual_prompt": "..."},\n'
            '    {"segment": "Body", "text": "...", "visual_prompt": "..."},\n'
            '    {"segment": "CTA", "text": "...", "visual_prompt": "..."}\n'
            "  ]\n"
            "}\n\n"
            "Requirements:\n"
            "- 'visual_prompt' should be descriptive (e.g., 'Cinematic shot of...', 'Close up of...').\n"
            "- Keep 'text' concise and engaging.\n"
        )

        payload = {
            "model": self.model,
            "prompt": user_prompt,
            "system": system_prompt,
            "stream": False,
            "format": "json"  # Enforce JSON mode
        }

        try:
            logger.info(f"Generating script for topic: {topic}")
            response = requests.post(self.api_url, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            response_text = result.get("response", "")

            # Attempt to parse JSON
            try:
                data = json.loads(response_text)
                logger.success(f"Successfully generated script for '{topic}'")
                return data
            except json.JSONDecodeError:
                logger.error(f"Failed to parse JSON response: {response_text}")
                # Fallback: Try extracting JSON if wrapped in code blocks
                match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if match:
                    return json.loads(match.group())
                raise

        except requests.exceptions.RequestException as e:
            logger.error(f"Ollama API Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected Error: {e}")
            raise

if __name__ == "__main__":
    # Quick test
    client = LLMClient()
    try:
        res = client.generate_script("The invention of the lightbulb")
        print(json.dumps(res, indent=2))
    except Exception as e:
        print(f"Test failed: {e}")
