"""
Visualization utilities for evaluation reports
"""

import matplotlib.pyplot as plt
import numpy as np
import torch
from typing import List, Dict, Optional
from pathlib import Path


def plot_spectrogram(
    audio: np.ndarray,
    sample_rate: int = 16000,
    save_path: Optional[Path] = None
):
    """Plot Mel-spectrogram of audio"""
    # TODO: Implement spectrogram plotting
    fig, ax = plt.subplots(figsize=(10, 4))
    # ... plotting code ...
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()


def plot_roc_curve(
    y_true: List[int],
    y_scores: np.ndarray,
    save_path: Optional[Path] = None
):
    """Plot ROC curve for classification"""
    from sklearn.metrics import roc_curve, auc
    
    fpr, tpr, _ = roc_curve(y_true, y_scores)
    roc_auc = auc(fpr, tpr)
    
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, label=f'ROC curve (AUC = {roc_auc:.2f})')
    plt.plot([0, 1], [0, 1], 'k--', label='Random')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curve')
    plt.legend()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()


def plot_training_history(
    history: Dict[str, List[float]],
    save_path: Optional[Path] = None
):
    """Plot training/validation loss and accuracy"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    
    epochs = range(1, len(history['train_loss']) + 1)
    
    # Loss plot
    axes[0].plot(epochs, history['train_loss'], label='Train Loss')
    if 'val_loss' in history:
        axes[0].plot(epochs, history['val_loss'], label='Val Loss')
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Loss')
    axes[0].set_title('Training Loss')
    axes[0].legend()
    axes[0].grid(True)
    
    # Accuracy plot
    if 'val_acc' in history:
        axes[1].plot(epochs, history['val_acc'], label='Val Accuracy')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('Accuracy')
        axes[1].set_title('Validation Accuracy')
        axes[1].legend()
        axes[1].grid(True)
    
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()


def plot_latency_analysis(
    latencies: Dict[str, float],
    save_path: Optional[Path] = None
):
    """Plot latency analysis (histogram, percentiles)"""
    # TODO: Implement latency visualization
    pass

