"""examples/onnx_inference.py

Small example that demonstrates exporting a PyTorch model to ONNX and running
inference with ONNX Runtime. The script is defensive: if `torch` or
`onnxruntime` are not installed it prints instructions and exits cleanly so it
is safe to run in CI without heavy ML dependencies.

Usage (PowerShell):
    python .\examples\onnx_inference.py

This script writes to `models/resnet18.onnx` when `torch` is available.
"""

from __future__ import annotations

import os
import sys
import numpy as np


def export_with_torch(onnx_path: str) -> bool:
    try:
        import torch
        import torchvision
    except Exception:
        print("torch not available — skipping export. To enable export, install torch.")
        return False

    try:
        print("Exporting a pretrained resnet18 to ONNX (models/resnet18.onnx)...")
        model = torchvision.models.resnet18(pretrained=True).eval()
        dummy = torch.randn(1, 3, 224, 224)
        os.makedirs(os.path.dirname(onnx_path), exist_ok=True)
        torch.onnx.export(model, dummy, onnx_path, opset_version=13, input_names=["input"], output_names=["output"]) 
        print("Export complete.")
        return True
    except Exception as e:
        print("Failed to export with torch:", e)
        return False


def run_inference_onnx(onnx_path: str) -> bool:
    try:
        import onnxruntime as ort
    except Exception:
        print("onnxruntime not available — skipping inference. To enable inference, install onnxruntime.")
        return False

    if not os.path.exists(onnx_path):
        print(f"ONNX model not found at {onnx_path} — nothing to run.")
        return False

    try:
        print("Running inference with onnxruntime (CPU)...")
        sess = ort.InferenceSession(onnx_path, providers=["CPUExecutionProvider"])
        # create a random input matching ResNet-18 expected shape
        img = np.random.rand(1, 3, 224, 224).astype(np.float32)
        out = sess.run(None, {"input": img})
        print("Inference successful. Output shapes:", [o.shape for o in out])
        return True
    except Exception as e:
        print("Failed to run inference with onnxruntime:", e)
        return False


def main() -> int:
    onnx_path = os.path.join("models", "resnet18.onnx")

    exported = export_with_torch(onnx_path)

    # If export didn't happen, we still attempt to run inference in case the
    # user already has an ONNX file in models/ or the environment has onnxruntime
    _ = run_inference_onnx(onnx_path)

    print("Done. See README for instructions to install torch and onnxruntime on Windows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
