# Adversarial Attacks

This project implements common adversarial attack methods used in machine learning security research.

## Attacks Implemented

### 1. Fast Gradient Sign Method (FGSM)
- One-step gradient-based attack
- Simple but effective baseline
- Linear model of network behavior

### 2. Projected Gradient Descent (PGD)
- Multi-step iterative attack
- More powerful than FGSM
- Projected to maintain perturbation budget

### 3. Carlini & Wagner (C&W)
- Optimization-based attack
- Finds minimal perturbation for misclassification
- Strong attack force many defense mechanisms

## Getting Started

See notebooks in this directory for interactive implementations.

## References

- Goodfellow et al., "Explaining and Harnessing Adversarial Examples" (FGSM)
- Madry et al., "Towards Deep Learning Models Resistant to Adversarial Attacks" (PGD)
- Carlini & Wagner, "Towards Evaluating the Robustness of Neural Networks" (C&W)
