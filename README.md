# EMG Signal Processing and Advanced Filtering Techniques

A comprehensive Python project for EMG (Electromyography) signal processing, featuring advanced filtering techniques including IIR filters, Variational Mode Decomposition (VMD), and Empirical Wavelet Transform (EWT).

## �� Project Overview

This project demonstrates state-of-the-art signal processing techniques for EMG data analysis, including:

- **Noise Injection**: Realistic EMG noise simulation
- **IIR Filtering**: Multiple filter types (Butterworth, Chebyshev, Elliptic, Notch)
- **Advanced Decomposition**: VMD and EWT for adaptive signal processing
- **Performance Analysis**: Comprehensive metrics and visualizations

## 📊 Dataset

The project uses EMG data from the S1 dataset containing:
- **3 files**: S1_A1_E1.mat, S1_A1_E2.mat, S1_A1_E3.mat
- **10 EMG channels** per file
- **22 glove sensors** for gesture recognition
- **Stimulus information** for gesture classification

## 🚀 Features

### Signal Processing Techniques
- **IIR Filters**: Butterworth, Chebyshev Type I/II, Elliptic bandpass filters
- **Notch Filtering**: 60Hz powerline interference removal
- **VMD**: Variational Mode Decomposition for adaptive signal separation
- **EWT**: Empirical Wavelet Transform with improved peak detection

### Noise Simulation
- **White Gaussian Noise**: Electronic amplifier noise
- **Powerline Interference**: 60Hz + harmonics
- **Electrode Shift**: Baseline drift and sudden jumps
- **Motion Artifacts**: Muscle and cable movement simulation
- **EMI**: Electromagnetic interference from nearby devices

## 🛠️ Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/EMG-Signal-Processing.git
cd EMG-Signal-Processing
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## �� Usage

### Jupyter Notebook (Recommended)
```bash
jupyter notebook data/script.ipynb
```

## 📊 Results

The project provides comprehensive analysis including:
- **SNR Improvement**: VMD typically achieves 15-20 dB SNR
- **Noise Reduction**: EWT shows excellent powerline interference removal
- **Signal Fidelity**: Correlation coefficients > 0.95 for best methods

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## �� Acknowledgments

- **VMD Implementation**: Based on the vmdpy library
- **EMG Dataset**: S1 gesture recognition dataset
- **Signal Processing**: Scipy and NumPy libraries
