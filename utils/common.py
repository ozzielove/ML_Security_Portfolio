"""
Common utility functions for adversarial ML experiments
"""

import numpy as np
import torch
from typing import Union, Tuple


def normalize_image(image: Union[np.ndarray, torch.Tensor], 
                   mean: Tuple[float, ...] = (0.5, 0.5, 0.5),
                   std: Tuple[float, ...] = (0.5, 0.5, 0.5)) -> Union[np.ndarray, torch.Tensor]:
    """
    Normalize image using mean and standard deviation.
    
    Args:
        image: Image array (numpy or torch)
        mean: Normalization mean per channel
        std: Normalization std per channel
        
    Returns:
        Normalized image
    """
    if isinstance(image, torch.Tensor):
        return (image - torch.tensor(mean).view(-1, 1, 1)) / torch.tensor(std).view(-1, 1, 1)
    else:
        mean_arr = np.array(mean).reshape(-1, 1, 1)
        std_arr = np.array(std).reshape(-1, 1, 1)
        return (image - mean_arr) / std_arr


def clip_tensor(tensor: torch.Tensor, 
                min_val: float = 0.0, 
                max_val: float = 1.0) -> torch.Tensor:
    """
    Clip tensor values to a specified range.
    
    Args:
        tensor: Input tensor
        min_val: Minimum value
        max_val: Maximum value
        
    Returns:
        Clipped tensor
    """
    return torch.clamp(tensor, min=min_val, max=max_val)


def calculate_perturbation_budget(epsilon: float, 
                                  input_range: Tuple[float, float] = (0, 1)) -> float:
    """
    Calculate perturbation budget as percentage of input range.
    
    Args:
        epsilon: Perturbation magnitude
        input_range: Tuple of (min, max) input values
        
    Returns:
        Perturbation as percentage of range
    """
    range_size = input_range[1] - input_range[0]
    return (epsilon / range_size) * 100
