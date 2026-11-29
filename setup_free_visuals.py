import os
from pathlib import Path

def setup_free_visual_stack():
    print("Setting up free open-source stack structure...")

    # 3. Create a helper for local generation
    helper_code = '''import torch
from diffusers import StableDiffusionPipeline

def generate_scene_image(prompt, output_path):
    # Free, local inference
    model_id = "runwayml/stable-diffusion-v1-5"
    pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float32)
    pipe = pipe.to("cpu") # Runs on CPU, no GPU cost

    image = pipe(prompt).images[0]
    image.save(output_path)
    print(f"Generated scene at {output_path}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    parser.add_argument("output")
    args = parser.parse_args()
    generate_scene_image(args.prompt, args.output)
'''
    Path("src/ai_visual_generator.py").write_text(helper_code)
    print("AI Visual Generator script created at src/ai_visual_generator.py")

if __name__ == "__main__":
    setup_free_visual_stack()
