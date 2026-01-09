"""
Evaluation metrics: accuracy, latency, noise reduction
"""

import torch
import numpy as np
from typing import Dict, List
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, roc_auc_score


def evaluate_siren_detector(
    model: torch.nn.Module,
    test_loader: torch.utils.data.DataLoader,
    device: str = "cuda"
) -> Dict[str, float]:
    """Evaluate siren detector on test set"""
    model.eval()
    all_preds = []
    all_targets = []
    
    with torch.no_grad():
        for audio, labels in test_loader:
            audio = audio.to(device)
            labels = labels.to(device)
            outputs = model(audio)
            _, preds = torch.max(outputs, 1)
            all_preds.extend(preds.cpu().numpy())
            all_targets.extend(labels.cpu().numpy())
    
    accuracy = accuracy_score(all_targets, all_preds)
    precision, recall, f1, _ = precision_recall_fscore_support(
        all_targets, all_preds, average='weighted'
    )
    
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1
    }


def evaluate_anc_performance(
    model: torch.nn.Module,
    test_loader: torch.utils.data.DataLoader,
    device: str = "cuda"
) -> Dict[str, float]:
    """Evaluate ANC engine performance"""
    model.eval()
    noise_reductions = []
    
    with torch.no_grad():
        for noisy_audio, clean_audio in test_loader:
            noisy_audio = noisy_audio.to(device)
            clean_audio = clean_audio.to(device)
            anc_signal = model(noisy_audio)
            cancelled = noisy_audio + anc_signal
            
            # Calculate noise reduction in dB
            noise_power = torch.mean((noisy_audio - clean_audio) ** 2)
            residual_power = torch.mean((cancelled - clean_audio) ** 2)
            if residual_power > 0:
                reduction_db = 10 * torch.log10(noise_power / residual_power)
                noise_reductions.append(reduction_db.item())
    
    return {
        "mean_noise_reduction_db": np.mean(noise_reductions),
        "std_noise_reduction_db": np.std(noise_reductions),
        "min_noise_reduction_db": np.min(noise_reductions),
        "max_noise_reduction_db": np.max(noise_reductions)
    }


def measure_latency(
    model: torch.nn.Module,
    input_shape: tuple,
    device: str = "cuda",
    num_runs: int = 100
) -> Dict[str, float]:
    """Measure inference latency"""
    model.eval()
    model = model.to(device)
    
    # Warmup
    dummy_input = torch.randn(1, *input_shape).to(device)
    with torch.no_grad():
        for _ in range(10):
            _ = model(dummy_input)
    
    # Measure latency
    import time
    latencies = []
    for _ in range(num_runs):
        start = time.time()
        with torch.no_grad():
            _ = model(dummy_input)
        if device == "cuda":
            torch.cuda.synchronize()
        end = time.time()
        latencies.append((end - start) * 1000)  # Convert to ms
    
    return {
        "mean_latency_ms": np.mean(latencies),
        "std_latency_ms": np.std(latencies),
        "min_latency_ms": np.min(latencies),
        "max_latency_ms": np.max(latencies),
        "p95_latency_ms": np.percentile(latencies, 95),
        "p99_latency_ms": np.percentile(latencies, 99)
    }




