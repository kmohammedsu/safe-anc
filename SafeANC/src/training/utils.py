"""
Training utilities: loss functions, metrics, callbacks
"""

import torch
import torch.nn as nn
from typing import Dict, List


def calculate_accuracy(predictions: torch.Tensor, targets: torch.Tensor) -> float:
    """Calculate classification accuracy"""
    _, predicted = torch.max(predictions, 1)
    correct = (predicted == targets).sum().item()
    return correct / targets.size(0)


def calculate_noise_reduction_db(
    original: torch.Tensor,
    cancelled: torch.Tensor
) -> float:
    """Calculate noise reduction in decibels"""
    original_power = torch.mean(original ** 2)
    cancelled_power = torch.mean(cancelled ** 2)
    if cancelled_power > 0:
        reduction_db = 10 * torch.log10(original_power / cancelled_power)
        return reduction_db.item()
    return 0.0


class EarlyStopping:
    """Early stopping callback"""
    
    def __init__(self, patience: int = 10, min_delta: float = 0.0):
        self.patience = patience
        self.min_delta = min_delta
        self.counter = 0
        self.best_loss = float('inf')
    
    def __call__(self, val_loss: float) -> bool:
        """Return True if training should stop"""
        if val_loss < self.best_loss - self.min_delta:
            self.best_loss = val_loss
            self.counter = 0
        else:
            self.counter += 1
        
        return self.counter >= self.patience




