"""E02 环境自检脚本 · 运行: python shared/env_check.py"""
import sys

print("Python:", sys.version.split()[0])

try:
    import torch
except ImportError:
    print("PyTorch: 未安装（参考 episodes/E02/env_setup.md）")
    raise SystemExit

print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    n = torch.cuda.device_count()
    print("CUDA devices:", n)
    for i in range(n):
        print(f"  [{i}] {torch.cuda.get_device_name(i)}")
else:
    print("提示: False 通常是驱动过旧或装成 CPU 版，见 episodes/E02/env_setup.md 坑 3")
