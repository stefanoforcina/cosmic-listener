# Cosmic Listener

<p align="center">
  <img src="images/logo.png" width="400">
</p>

Cosmic Listener combines scientific data processing with an interactive interface, allowing users to explore radio signals, analyze spectra, and identify anomalies that may indicate non-random patterns.
The application is built to support both exploratory analysis and structured signal detection pipelines.

Core Features

Automatic Signal Detection

- Batch download and analysis of datasets
- Signal detection based on configurable SNR thresholds
- Identification of consecutive channel anomalies
- Real-time logging and progress tracking
- Manual Analysis
- Interactive exploration of data
- Fine-tuning of thresholds and parameters
- Direct inspection of signal behavior
- Custom analysis workflows

Signal Visualization

- Waterfall plots
- Spectral analysis
- Light curve visualization
- Channel-based statistics

Target Exploration (Aladin Integration)

- Visualization of astronomical targets
- Sky context exploration using Aladin Lite
- Coordinate-based target analysis
- Interactive sky viewer embedded in the application

Data Management & Export

- Organized dataset handling
- Export results for external analysis
- Logging and reproducibility of analysis sessions

Architecture

- Core layer: data processing, signal analysis, file management
- UI layer: PyQt-based interface with modular tabs
- Visualization layer: plotting and interactive views

Getting Started

- git clone https://github.com/stefanoforcina/cosmic-listener.git
- cd cosmic-listener
- python main.py

Use Cases

- Radio astronomy signal exploration
- SETI-oriented anomaly detection
- Educational demonstrations of signal processing
- Experimental data analysis workflows

Status

Active development — features and workflows are continuously evolving.
