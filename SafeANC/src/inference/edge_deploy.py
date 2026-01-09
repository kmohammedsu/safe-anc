"""
Edge deployment for Raspberry Pi and similar devices
"""

import numpy as np
from typing import Optional, Tuple
from .detector import RealTimeSirenDetector
from .canceller import RealTimeANC


class EdgeSafeANC:
    """Optimized SafeANC system for edge devices"""
    
    def __init__(
        self,
        siren_model_path: str,
        anc_model_path: str,
        device: str = "cpu"
    ):
        self.siren_detector = RealTimeSirenDetector(siren_model_path, device)
        self.anc_canceller = RealTimeANC(anc_model_path, device)
        self.is_siren_active = False
    
    def process_audio(self, audio_input: np.ndarray) -> Tuple[np.ndarray, bool]:
        """
        Process audio: detect sirens and apply ANC if needed
        
        Returns:
            (processed_audio, siren_detected)
        """
        # Detect siren
        is_siren, siren_type = self.siren_detector.detect(audio_input)
        self.is_siren_active = is_siren
        
        if is_siren:
            # Apply ANC to cancel siren
            anti_noise = self.anc_canceller.process(audio_input)
            processed_audio = audio_input + anti_noise
        else:
            # Normal ANC for ambient noise
            anti_noise = self.anc_canceller.process(audio_input)
            processed_audio = audio_input + anti_noise
        
        return processed_audio, is_siren


if __name__ == "__main__":
    # TODO: Add Raspberry Pi main loop
    pass

