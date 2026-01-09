# SafeANC Architecture

## System Overview

SafeANC is a two-stage machine learning system:

1. **Siren Detection Stage**: Identifies emergency vehicle sirens in real-time audio
2. **ANC Stage**: Applies active noise cancellation while preserving detected sirens

## Components

### 1. Siren Detector (`src/models/siren_detector.py`)

- **Architecture**: Convolutional Neural Network (CNN)
- **Input**: Mel-spectrogram of audio chunk
- **Output**: Classification probabilities (none, ambulance, firetruck, police)
- **Purpose**: Real-time siren identification

### 2. ANC Engine (`src/models/anc_engine.py`)

- **Architecture**: LSTM/RNN-based neural network
- **Input**: Audio features (Mel-spectrogram or raw audio)
- **Output**: Anti-noise signal
- **Purpose**: Generate cancellation signal to reduce noise

### 3. Combined System (`src/models/combined_system.py`)

- Integrates both siren detector and ANC engine
- Conditional ANC: stronger cancellation when no siren detected
- Preserves siren signals when detected

## Data Pipeline

1. **Raw Data** (`data/raw/`): Original audio files
2. **Preprocessing** (`src/data/preprocessor.py`):
   - Resampling to 16kHz
   - Mel-spectrogram conversion
   - Normalization
3. **Augmentation** (`src/data/augmentation.py`):
   - Mixing sirens
   - Noise injection
   - Time shifting
4. **Processed Data** (`data/processed/`): Ready for training

## Training Pipeline

1. **Siren Detector Training** (`src/training/train_siren.py`):
   - Supervised learning with labeled siren data
   - Cross-entropy loss
   - Validation on held-out set

2. **ANC Engine Training** (`src/training/train_anc.py`):
   - Learn to generate anti-noise from noisy audio
   - MSE loss between target and predicted cancellation
   - Noise reduction metrics

## Inference Pipeline

1. **Real-time Audio Stream**:
   - Chunk-based processing (1024 samples)
   - Overlapping windows for continuity

2. **Siren Detection**:
   - Extract features from chunk
   - Run through siren detector
   - Threshold-based decision

3. **ANC Processing**:
   - Generate anti-noise signal
   - Add to input audio
   - Output processed audio

## Edge Deployment

Optimized for Raspberry Pi:
- CPU-only inference
- Model quantization
- Reduced precision
- Efficient audio I/O

## Performance Targets

- **Latency**: < 10ms per chunk
- **Siren Detection Accuracy**: > 95%
- **Noise Reduction**: > 20dB for ambient noise
- **Siren Preservation**: Minimal distortion when siren detected

## Future Improvements

- Transformer-based architectures
- Multi-microphone array support
- Adaptive ANC based on environment
- Federated learning for privacy




