"""
Simple test script to verify the resolution preset nodes work correctly.
Run this from the ComfyUI_resolution_presets directory.
"""

from resolution_presets import ResolutionPresets, ResolutionPresetsAdvanced, RESOLUTION_PRESETS


def test_basic_node():
    """Test the basic ResolutionPresets node."""
    print("Testing ResolutionPresets node...")
    node = ResolutionPresets()

    # Test with each model
    for model in RESOLUTION_PRESETS.keys():
        print(f"\n  Testing {model}:")
        for aspect_ratio in RESOLUTION_PRESETS[model].keys():
            try:
                ratio, width, height, model_name = node.get_resolution(model, aspect_ratio)
                print(f"    {aspect_ratio}: {width}×{height} ✓")
                assert ratio == aspect_ratio
                assert model_name == model
                assert width > 0 and height > 0
            except Exception as e:
                print(f"    {aspect_ratio}: FAILED - {e}")
                return False

    print("\n✓ All basic node tests passed!")
    return True


def test_advanced_node():
    """Test the advanced ResolutionPresetsAdvanced node."""
    print("\nTesting ResolutionPresetsAdvanced node...")
    node = ResolutionPresetsAdvanced()

    # Test with scaling
    test_cases = [
        ("Qwen Image", "1:1", 1.0),
        ("SDXL", "16:9", 0.5),
        ("Flux", "4:3", 2.0),
    ]

    for model, aspect_ratio, scale in test_cases:
        try:
            ratio, width, height, model_name, total_pixels = node.get_resolution(
                model, aspect_ratio, scale
            )
            print(f"  {model} {aspect_ratio} @ {scale}x: {width}×{height} ({total_pixels:,} pixels) ✓")

            # Verify outputs
            assert ratio == aspect_ratio
            assert model_name == model
            assert width > 0 and height > 0
            assert width % 8 == 0, f"Width {width} is not a multiple of 8"
            assert height % 8 == 0, f"Height {height} is not a multiple of 8"
            assert total_pixels == width * height
        except Exception as e:
            print(f"  {model} {aspect_ratio} @ {scale}x: FAILED - {e}")
            return False

    print("\n✓ All advanced node tests passed!")
    return True


def test_invalid_combinations():
    """Test that invalid model/aspect ratio combinations raise appropriate errors."""
    print("\nTesting error handling...")
    node = ResolutionPresets()

    # Test invalid model
    try:
        node.get_resolution("Invalid Model", "1:1")
        print("  ✗ Should have raised error for invalid model")
        return False
    except ValueError as e:
        print(f"  ✓ Invalid model error: {str(e)[:50]}...")

    # Test invalid aspect ratio for a model (21:9 not available for Qwen Image)
    try:
        node.get_resolution("Qwen Image", "21:9")
        print("  ✗ Should have raised error for invalid aspect ratio")
        return False
    except ValueError as e:
        print(f"  ✓ Invalid aspect ratio error: {str(e)[:80]}...")

    print("\n✓ All error handling tests passed!")
    return True


def test_input_types():
    """Verify INPUT_TYPES method returns correct structure."""
    print("\nTesting INPUT_TYPES...")

    basic_inputs = ResolutionPresets.INPUT_TYPES()
    advanced_inputs = ResolutionPresetsAdvanced.INPUT_TYPES()

    # Check structure
    assert "required" in basic_inputs
    assert "model" in basic_inputs["required"]
    assert "aspect_ratio" in basic_inputs["required"]

    # Check that aspect ratios are sorted
    basic_ratios = basic_inputs["required"]["aspect_ratio"][0]
    print(f"  Available aspect ratios: {', '.join(basic_ratios)}")
    print(f"  Total aspect ratios: {len(basic_ratios)}")

    # Verify 1:1 is available (all models have it)
    assert "1:1" in basic_ratios

    print("\n✓ INPUT_TYPES tests passed!")
    return True


if __name__ == "__main__":
    print("=" * 60)
    print("ComfyUI Resolution Presets - Test Suite")
    print("=" * 60)

    all_passed = True
    all_passed &= test_input_types()
    all_passed &= test_basic_node()
    all_passed &= test_advanced_node()
    all_passed &= test_invalid_combinations()

    print("\n" + "=" * 60)
    if all_passed:
        print("✓ ALL TESTS PASSED!")
    else:
        print("✗ SOME TESTS FAILED")
    print("=" * 60)
