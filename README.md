# CineForge-3D

## Kaggle GPU bridge

Import `CineForge_Kaggle.ipynb` into a private Kaggle notebook. Enable Internet and NVIDIA GPU, review the notebook and benchmark.py, then Run All. The notebook clones this public repository, installs Blender 4.5.0 and renders one Cycles benchmark frame with bounded subprocess timeouts. Outputs: `/kaggle/working/benchmark.png` and `/kaggle/working/report.json`. Share the report to verify the GPU backend and timing.

No credentials are needed for this public repository. Never commit secrets or private assets. This is a manually triggered bridge; it does not allow ChatGPT to start or control Kaggle sessions directly. Stop the GPU session after testing.
