import os
import cohere
from src.image_utils import encode_image

API_KEY = os.getenv("COHERE_API_KEY")

if API_KEY is None:
    raise ValueError("COHERE_API_KEY not set")

co = cohere.ClientV2(API_KEY)

def query_vlm(
    image_path: str,
    image_id: str,
    prompt: str,
    model: str = "command-a-03-2025",
    temperature: float = 0.2
):
    encoded_image = encode_image(image_path)

    response = co.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": "image/jpeg",
                            "data": encoded_image
                        }
                    }
                ]
            }
        ],
        temperature=temperature
    )

    return response
