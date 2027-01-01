# E02 环境搭建 · 命令速查与坑急救

> 对应 B 站视频《从零手搓大模型》E02。所有命令 Windows 下在 Anaconda Prompt（或任意新开的终端）执行。

## 一、命令速查

```bash
# 1. 创建并激活环境（Python 3.11）
conda create -n limi python=3.11
conda activate limi

# 2. 显卡自检（N 卡）
nvidia-smi

# 3. 安装 PyTorch（锁 2.14.1，按显卡二选一）
#    RTX 50 系（Blackwell）：
pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cu130
#    GTX 10 系 ～ RTX 40 系：
pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cu126
#    无显卡：把末尾换成 cpu
#    为什么分两档：CUDA 13 不认 10 系老卡，cu126 不认 50 系新卡

# 4. 环境自检
python shared/env_check.py
```

- Miniconda 国内下载：https://mirrors.tuna.tsinghua.edu.cn/anaconda/miniconda/ （选 `Miniconda3-latest-Windows-x86_64.exe`，安装时勾选 Add to PATH）
- VSCode：装微软官方 Python 扩展 → `Ctrl+Shift+P` → Python: Select Interpreter → 选 `limi`

## 二、坑急救

| # | 现象 | 原因与解法 |
|---|------|-----------|
| 1 | `conda 不是内部或外部命令` | 安装时没勾 Add to PATH。重装并勾选，或改用开始菜单的 Anaconda Prompt |
| 2 | 首次 `conda create` 要求接受 ToS | 新版 conda（25.x+）首次使用需运行提示中给出的 `conda tos accept --override-channels --channel ...` 三条命令后重试 |
| 3 | pip 下载慢 | 普通库加 `-i https://pypi.tuna.tsinghua.edu.cn/simple`；PyTorch 本体保持官方 index-url（2GB+ 大文件，错峰下载更快） |
| 4 | `CUDA available: False` | ① 显卡驱动太旧 → 到 NVIDIA 官网更新驱动；② CUDA 变体装错（50 系装了 cu126）→ 按速查第 3 条重装；③ 装成了 CPU 版 → 重装 |
| 5 | `nvidia-smi` 报错 | 非 N 卡（A 卡/核显）属正常，直接用 Kaggle 云方案 |
| 6 | Kaggle 手机验证码收不到 | 换时段重试，或换邮箱重新注册；必须完成 Phone Verification 才能用 GPU |
| 7 | Kaggle 提示配额用完 | 每周自动重置（30 小时/周），不用慌 |

## 三、Kaggle 快速通道

1. https://www.kaggle.com 注册（支持 Google 账号）
2. 头像 → Settings → Phone Verification（支持国内 +86 手机号）
3. Create → New Notebook → 右侧 Session options → Accelerator → **GPU T4 x2**
4. 验证代码：

```python
import torch
print(torch.__version__, torch.cuda.is_available(), torch.cuda.device_count())
# 期望输出形如: 2.x.x True 2
```
