"""
test_autotube_growth.py
Automated test suite for Autotube retention and packaging upgrades.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

def test_semantic_loop():
    from src.advanced_pipeline_upgrades import apply_semantic_loop
    script = "Black holes are eating the universe. They swallow light."
    looped = apply_semantic_loop(script)
    assert "black holes are eating the universe" in looped.lower()
    print("✓ Semantic loop test passed:", looped)

def test_hook_scoring():
    from src.agents.packaging_agent import score_hook
    hook = "You have 5 seconds to realize why water is burning."
    score = score_hook(hook)
    assert score > 50
    print(f"✓ Hook scoring test passed: score={score}")

def test_title_linter():
    from src.agents.packaging_agent import lint_title_and_thumbnail
    result = lint_title_and_thumbnail("Why Black Holes Are Amazing")
    assert any(i[0] == 'banned_prefix' for i in result['issues'])
    print("✓ Title linter successfully flagged banned 'Why' prefix:", result['issues'])

if __name__ == "__main__":
    test_semantic_loop()
    test_hook_scoring()
    test_title_linter()
    print("\nAll growth & retention verification tests passed successfully!")
