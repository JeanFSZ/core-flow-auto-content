from pathlib import Path

# -----------------------------------------------------------------------------
# Base Project Paths
# -----------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
TEMP_DIR = BASE_DIR / "temp"

# Ensure core directories exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
TEMP_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# Hardware Acceleration & Rendering (Apple Silicon M4)
# -----------------------------------------------------------------------------
# Mandatory for M4 performance
FFMPEG_ENCODER = "h264_videotoolbox" 

# -----------------------------------------------------------------------------
# AI / LLM Configuration
# -----------------------------------------------------------------------------
OLLAMA_API_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5-coder:32b"  # Fallback to "qwen2.5-coder:14b" if needed

# -----------------------------------------------------------------------------
# Content Styling
# -----------------------------------------------------------------------------
# Yellow text, black outline, bold - Optimized for TikTok/Reels/Shorts
TIKTOK_SUBTITLE_STYLE = "font='Arial-Bold', color='yellow', stroke_color='black', stroke_width=2"
