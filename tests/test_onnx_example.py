from examples import onnx_inference


def test_onnx_example_runs():
    # The example is defensive and should exit cleanly (return 0) even if torch
    # or onnxruntime aren't installed. We assert it returns 0.
    assert onnx_inference.main() == 0
