# ML Security Portfolio

A comprehensive portfolio of machine learning security projects, research, and adversarial machine learning explorations.

## Overview

This portfolio showcases practical implementations and research in:
- **Adversarial Attacks**: FGSM, PGD, C&W attacks and defenses
- **Model Robustness**: Evaluating and improving model resilience
- **Privacy Attacks**: Membership inference, model inversion attacks
- **Defense Mechanisms**: Adversarial training, certified defenses
- **Security Analysis**: Interpretability and model vulnerabilities

## Directory Structure

```
ML_Security_Portfolio/
├── projects/              # Main project implementations
│   ├── 01_adversarial_attacks/    # Adversarial attack demonstrations
│   ├── 02_model_robustness/       # Robustness evaluation frameworks
│   └── 03_privacy_attacks/        # Privacy attack research
├── notebooks/             # Jupyter notebooks for exploration
├── research/              # Research papers and references
├── utils/                 # Utility functions and helpers
├── requirements.txt       # Python dependencies
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. Clone the repository:
```bash
git clone https://github.com/ozzielove/ML_Security_Portfolio.git
cd ML_Security_Portfolio
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Framework Choice

This portfolio supports both **PyTorch** and **TensorFlow**:

- **PyTorch**: Recommended for security research (more flexible, easier to debug adversarial attacks)
- **TensorFlow**: Great for production-grade models and deployment

Both are included in `requirements.txt`. Start with PyTorch if unsure!

## Projects

### 01 Adversarial Attacks
Implementations of common adversarial attack methods:
- Fast Gradient Sign Method (FGSM)
- Projected Gradient Descent (PGD)
- Carlini & Wagner (C&W) Attack

### 02 Model Robustness
Framework for evaluating and improving model robustness against adversarial inputs.

### 03 Privacy Attacks
Research into privacy vulnerabilities in machine learning models.

## Resources

- Papers in `research/` directory
- Jupyter notebooks for interactive exploration
- Utility functions for common operations

## Contributing

This is a personal portfolio for learning and exploration. Feel free to adapt and extend!

## License

MIT License - See LICENSE file for details

---

**Last Updated**: February 2026
