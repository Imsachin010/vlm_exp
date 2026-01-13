from src.experiment_runner import run_experiment

run_experiment(
    images_file="data/image_metadata.json",
    prompts_file="prompts/prompts_en.json",
    output_file="results/vlm_outputs.jsonl"
)
