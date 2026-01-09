"""
FastAPI server for SafeANC inference
"""

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import numpy as np
import torchaudio
import io
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.inference.edge_deploy import EdgeSafeANC
import yaml

app = FastAPI(title="SafeANC API", version="0.1.0")

# Load configuration
config_path = Path(__file__).parent.parent.parent / "config" / "inference_config.yaml"
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

# Initialize SafeANC system
siren_model_path = Path(__file__).parent.parent.parent / config['detector']['model_path']
anc_model_path = Path(__file__).parent.parent.parent / config['anc']['model_path']

try:
    system = EdgeSafeANC(
        siren_model_path=str(siren_model_path),
        anc_model_path=str(anc_model_path),
        device="cpu"
    )
    print("SafeANC system loaded successfully")
except Exception as e:
    print(f"Error loading models: {e}")
    system = None


@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "SafeANC API is running"}


@app.post("/process_audio")
async def process_audio(file: UploadFile = File(...)):
    """
    Process audio file for siren detection and ANC
    
    Returns:
        JSON with siren detection result and processed audio
    """
    if system is None:
        return JSONResponse(
            status_code=503,
            content={"error": "SafeANC system not loaded"}
        )
    
    try:
        # Read audio file
        audio_bytes = await file.read()
        audio_io = io.BytesIO(audio_bytes)
        
        # Load audio
        waveform, sample_rate = torchaudio.load(audio_io)
        audio_np = waveform.numpy()[0]  # Convert to mono numpy array
        
        # Process audio
        processed_audio, siren_detected = system.process_audio(audio_np)
        
        return {
            "siren_detected": bool(siren_detected),
            "sample_rate": int(sample_rate),
            "duration_seconds": float(len(processed_audio) / sample_rate),
            "message": "Siren detected!" if siren_detected else "No siren detected"
        }
    
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)




