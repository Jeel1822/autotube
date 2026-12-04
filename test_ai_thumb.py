
def test_ai_thumbnail_module():
    from src.ai_thumbnail_generator import generate_ai_thumbnail_background
    res = generate_ai_thumbnail_background("Testing supernova explosion", "output/test_thumb.jpg")
    assert res is not None
    print("✓ AI Thumbnail module test passed!")
