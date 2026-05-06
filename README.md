# Cosmic Listener

![Version](https://img.shields.io/badge/version-v1.0-8ec07c)
![Python](https://img.shields.io/badge/Python-3.11-83a598)
![Status](https://img.shields.io/badge/status-active-fabd2f)
![License](https://img.shields.io/badge/license-private-lightgrey)

<p align="center">
  <img src="images/logo.png" width="400">
</p>

Cosmic Listener combines scientific data processing with an interactive interface, allowing users to explore radio signals, analyze spectra, and identify anomalies that may indicate non-random patterns.
The application is built to support both exploratory analysis and structured signal detection pipelines.

<b>Data Source</b>

Cosmic Listener processes radio astronomy data provided by the Breakthrough Listen initiative.
Breakthrough Listen is a scientific program dedicated to searching for signs of extraterrestrial intelligence by collecting and analyzing vast amounts of radio signal data from space.
The application interacts with publicly available datasets through the official Breakthrough Listen APIs, enabling automated querying, downloading, and analysis of observational data.
This integration allows Cosmic Listener to work with real scientific data used in SETI research.

<h3><b>Core Features</b></h3><hr>
<b>Automatic Signal Detection</b>

- Batch download and analysis of datasets
- Signal detection based on configurable SNR thresholds
- Identification of consecutive channel anomalies
- Real-time logging and progress tracking
- Manual Analysis
- Interactive exploration of data
- Fine-tuning of thresholds and parameters
- Direct inspection of signal behavior
- Custom analysis workflows

<b>Signal Visualization</b>

- Waterfall plots
- Spectral analysis
- Light curve visualization
- Channel-based statistics

<b>Target Exploration (Aladin Integration)</b>

- Visualization of astronomical targets
- Sky context exploration using Aladin Lite
- Coordinate-based target analysis
- Interactive sky viewer embedded in the application

<b>Data Management & Export</b>

- Organized dataset handling
- Export results for external analysis
- Logging and reproducibility of analysis sessions

<b>Architecture</b>

- Core layer: data processing, signal analysis, file management
- UI layer: PyQt-based interface with modular tabs
- Visualization layer: plotting and interactive views

<b>Getting Started</b>

- git clone https://github.com/stefanoforcina/cosmic-listener.git
- cd cosmic-listener
- python main.py

<b>Use Cases</b>

- Radio astronomy signal exploration
- SETI-oriented anomaly detection
- Educational demonstrations of signal processing
- Experimental data analysis workflows

<b>Status</b>

<i>Active development — features and workflows are continuously evolving.</i>

<h3><b>Screenshot</b></h3><hr>

<img src="images/Screenshot_1.png" width="100%">
<img src="images/Screenshot_2.png" width="100%">
<img src="images/Screenshot_3.png" width="100%">
<img src="images/Screenshot_4.png" width="100%">
<img src="images/Screenshot_5.png" width="100%">
<img src="images/Screenshot_6.png" width="100%">
<img src="images/Screenshot_7.png" width="100%">
<img src="images/Screenshot_8.png" width="100%">
