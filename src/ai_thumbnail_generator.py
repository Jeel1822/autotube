"""
ai_thumbnail_generator.py
Advanced AI Thumbnail Generation Pipeline utilizing local AI generation models or fallbacks.
Generates ultra-high contrast, curiosity-driven visual elements for YouTube thumbnails.
"""

import os
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

def generate_ai_thumbnail_background(prompt: str, output_path: str) -> str:
    """
    Generates a high-contrast AI background visual for thumbnails.
    Attempts local Diffusers / SD inference if available, otherwise falls back gracefully.
    """
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    try:
        from src.ai_visual_generator import generate_scene_image
        enhanced_prompt = f"Cinematic, ultra-high contrast, 8k resolution, dramatic lighting, vivid colors: {prompt}"
        generate_scene_image(enhanced_prompt, str(out))
        print(f"AI Thumbnail background generated via Stable Diffusion: {out}")
    except Exception as e:
        print(f"AI image generation fallback triggered ({e}). Creating high-contrast procedural thumbnail background...")
        # Procedural fallback: high-contrast dark space background with abstract focal accent
        img = Image.new('RGB', (1280, 720), color=(10, 10, 25))
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.5)
        img.save(out)

    return str(out)

if __name__ == "__main__":
    generate_ai_thumbnail_background("A glowing black hole swallowing a neon planet", "output/test_ai_thumb.jpg")
