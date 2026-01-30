# Project Talos: AutoContent_M4

**Project Talos** is a local-first, high-performance content generation network designed exclusively for **Apple Silicon (M4)** hardware. It leverages the Unified Memory architecture and Apple's Neural Engine (ANE) / Metal Performance Shaders (MPS) to generate video, logic, and audio content entirely offline.

## 🚀 Architecture & Recommended Stack

Based on hardware analysis, the following stack ensures optimal performance on the M4 Pro chip:

| Service       | Model / Tool           | Hardware Target | Implementation Notes                                                  |
| :------------ | :--------------------- | :-------------- | :-------------------------------------------------------------------- |
| **LLM**       | **Qwen 2.5 Coder 32B** | GPU / RAM       | Run via Ollama (`Q4_K_M` GGUF). Fallback to 14B if RAM < 32GB.        |
| **Vision**    | **RT-DETR (ResNet)**   | GPU (MPS)       | NMS-free architecture prevents MPS bottlenecks. (Avoids AGPL YOLOv8). |
| **Assets**    | **SDXL Lightning**     | GPU (MPS)       | 4-step inference for sub-2 second image generation.                   |
| **Code**      | **Pygments**           | CPU             | Deterministic, fast syntax highlighting (replaces Carbon).            |
| **TTS**       | **MeloTTS**            | CPU             | Run on CPU to avoid MPS Conv1d bugs.                                  |
| **Subtitles** | **MLX-Whisper**        | ANE / GPU       | Uses Apple MLX framework for ~10x speedup over vanilla PyTorch.       |
| **Render**    | **FFmpeg**             | Media Engine    | **Mandatory**: Use `-c:v h264_videotoolbox` for hardware encoding.    |

## 🛠 Prerequisites

Ensure your environment meets the "Green" status requirements:

- **Hardware**: Apple Silicon Mac (M4 Pro/Max recommended).
- **OS**: macOS Sonoma or Sequoia.
- **Python**: Version **3.10** or higher (Required for compatible torch wheels).
- **External Tools**:
  - `ffmpeg` (must support `videotoolbox`).
  - `ollama` (running locally).

## 📦 Installation

### 1. System Dependencies

Install FFmpeg and Python (if needed) using Homebrew:

```bash
brew install ffmpeg python@3.11
```

### 2. Environment Setup

Create a virtual environment:

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 3. Install PyTorch Nightly (CRITICAL)

**Do not** simply run `pip install torch`. You must install the nightly build to get the latest Metal (MPS) improvements:

```bash
pip install --pre torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/nightly/cpu
```

### 4. Install Project Dependencies

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

Core settings are managed in `config/settings.py`.

- **Paths**: Automatically resolved using `pathlib`.
- **Rendering**: Defaults to `FFMPEG_ENCODER = "h264_videotoolbox"`.
- **AI**: Defaults to `OLLAMA_API_URL = "http://localhost:11434/api/generate"`.

## ✅ System Verification

Run the included health check script to validate your environment:

```bash
python3 check_system.py
```

Expected output for a ready system:

```text
✅ PASS: Python Version (3.1x)
✅ PASS: Apple Metal (MPS) Available
✅ PASS: FFmpeg Hardware Acceleration (videotoolbox)
✅ PASS: Ollama Connectivity
```

## 📜 License & Legal

- **Codebase**: MIT / Apache 2.0 (Check individual file headers).
- **Models**:
  - Qwen 2.5: Apache 2.0
  - RT-DETR: Apache 2.0
  - SDXL Lightning: OpenRAIL++
