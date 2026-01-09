"""
SafeANC deployment script for Raspberry Pi
Optimized for real-time audio processing on edge devices
"""

import numpy as np
import sounddevice as sd
import yaml
from pathlib import Path
import sys

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.inference.edge_deploy import EdgeSafeANC


def main():
    """Main execution loop for Raspberry Pi"""
    # Load configuration
    config_path = Path(__file__).parent.parent.parent / "config" / "inference_config.yaml"
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    
    # Initialize SafeANC system
    siren_model_path = Path(__file__).parent.parent.parent / config['detector']['model_path']
    anc_model_path = Path(__file__).parent.parent.parent / config['anc']['model_path']
    
    system = EdgeSafeANC(
        siren_model_path=str(siren_model_path),
        anc_model_path=str(anc_model_path),
        device="cpu"
    )
    
    # Audio stream parameters
    sample_rate = 16000
    chunk_size = config['anc']['buffer_size']
    
    print("SafeANC system started. Press Ctrl+C to stop.")
    
    def audio_callback(indata, outdata, frames, time, status):
        """Audio callback for real-time processing"""
        if status:
            print(f"Status: {status}")
        
        # Process audio chunk
        audio_input = indata[:, 0]  # Mono channel
        processed_audio, siren_detected = system.process_audio(audio_input)
        
        # Output processed audio
        outdata[:, 0] = processed_audio
        
        if siren_detected:
            print("SIREN DETECTED!")
    
    # Start audio stream
    try:
        with sd.Stream(
            samplerate=sample_rate,
            channels=1,
            blocksize=chunk_size,
            callback=audio_callback
        ):
            print("Audio stream active. Processing...")
            while True:
                sd.sleep(1000)
    except KeyboardInterrupt:
        print("\nStopping SafeANC system...")


if __name__ == "__main__":
    main()




