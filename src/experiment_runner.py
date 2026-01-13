import json
import os
from datetime import datetime
from src.cohere_client import query_vlm

def run_experiment(images_file, prompts_file, output_file):
    with open(images_file) as f:
        images = json.load(f)
    with open(prompts_file) as f:
        prompts = json.load(f)

    for img in images:
        image_path = img["image_path"]
        if not os.path.exists(image_path):
            print(f"Warning: Image not found at {image_path}, skipping...")
            continue
            
        for prompt_name, prompt_obj in prompts.items():
            try:
                response = query_vlm(
                    image_path=image_path,
                    image_id=img["image_id"],
                    prompt=prompt_obj["prompt"]
                )

                record = {
                    "image_id": img["image_id"],
                    "image_path": image_path,
                    "prompt_name": prompt_name,
                    "prompt": prompt_obj["prompt"],
                    "model": response.model,
                    "response_text": response.message.content[0].text,
                    "timestamp": datetime.utcnow().isoformat()
                }

                with open(output_file, "a") as f:
                    f.write(json.dumps(record) + "\n")
            except Exception as e:
                print(f"Error processing {img['image_id']} with prompt {prompt_name}: {e}")
