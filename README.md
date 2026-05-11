# Cosmic Listener

![Version](https://img.shields.io/badge/version-v1.0.0-8ec07c)
![Python](https://img.shields.io/badge/Python-3.11-83a598)
![Status](https://img.shields.io/badge/status-active-fabd2f)
![License](https://img.shields.io/badge/license-private-lightgrey)

<p align="center">
  <img src="images/logo.png" width="400">
</p>

<p>
Cosmic Listener combines scientific data processing with an interactive interface, allowing users to explore radio signals, analyze spectra, and identify anomalies that may indicate non-random patterns.
The application is built to support both exploratory analysis and structured signal detection pipelines.
</p>

<p><b>Data Source</b></p>

<p>
Cosmic Listener processes radio astronomy data provided by the Breakthrough Listen initiative.
Breakthrough Listen is a scientific program dedicated to searching for signs of extraterrestrial intelligence by collecting and analyzing vast amounts of radio signal data from space.
The application interacts with publicly available datasets through the official Breakthrough Listen APIs, enabling automated querying, downloading, and analysis of observational data.
This integration allows Cosmic Listener to work with real scientific data used in SETI research.
</p>

<h3><b>Core Features</b></h3><hr>
<p><b>Automatic Signal Detection</b></p>

<ul>
    <li>Batch download and analysis of datasets</li>
    <li>Signal detection based on configurable SNR thresholds</li>
    <li>Identification of consecutive channel anomalies</li>
    <li>Real-time logging and progress tracking</li>
    <li>Manual Analysis</li>
    <li>Interactive exploration of data</li>
    <li>Fine-tuning of thresholds and parameters</li>
    <li>Direct inspection of signal behavior</li>
    <li>Custom analysis workflows</li>
</ul>

<p><b>Signal Visualization</b></p>

<ul>
    <li>Waterfall plots</li>
    <li>Spectral analysis</li>
    <li>Light curve visualization</li>
    <li>Channel-based statistics</li>
</ul>

<p><b>Target Exploration (Aladin Integration)</b></p>

<ul>
  <li>Visualization of astronomical targets</li>
  <li>Sky context exploration using Aladin Lite</li>
  <li>Coordinate-based target analysis</li>
  <li>Interactive sky viewer embedded in the application</li>
</ul>

<p><b>Data Management & Export</b></p>

<ul>
  <li>Organized dataset handling</li>
  <li>Export results for external analysis</li>
  <li>Logging and reproducibility of analysis sessions</li>
</ul>

<p><b>Architecture</b></p>

<ul>
  <li>Core layer: data processing, signal analysis, file management</li>
  <li>UI layer: PyQt-based interface with modular tabs</li>
  <li>Visualization layer: plotting and interactive views</li>
</ul>

<p><b>Getting Started</b></p>

<ul>
  <li><code>git clone https://github.com/stefanoforcina/cosmic-listener.git</code></li>
  <li><code>cd cosmic-listener</code></li>
  <li><code>python main.py</code></li>
</ul>

<p><b>Use Cases</b></p>

<ul>
  <li>Radio astronomy signal exploration</li>
  <li>SETI-oriented anomaly detection</li>
  <li>Educational demonstrations of signal processing</li>
  <li>Experimental data analysis workflows</li>
</ul>

<p><b>Status</b></p>

<p><i>Active development — features and workflows are continuously evolving.</i></p>

<h3><b>Suggested Workflow</b></h3><hr>
<p>The software is designed around a two-step analysis workflow.</p>
<p><b>1. Automatic Analysis</b></p>
<p>Start with the Automatic tab to quickly download and analyze a large number of .fil files from the SETI Open Data archive.<br>
<p>This mode is intended for:</p>
<ul>
  <li>Bulk processing</li>
  <li>Fast screening</li>
  <li>Identifying potentially interesting signals</li>
  <li>Reducing the number of files that require detailed inspection</li>
</ul>
<p>The automatic analysis provides a preliminary evaluation of each file and helps highlight unusual or promising candidates.</p>

<p><b>2. Manual Analysis</b></p>
<p>If a file appears interesting in the Results tab, it can then be opened in the Manual analysis section.</p>
<p>The manual mode is designed for deeper and more detailed inspection, offering:</p>
<ul>
  <li>Advanced visualization tools</li>
  <li>Closer examination of waterfalls and signal structures</li>
  <li>More accurate parameter inspection</li>
  <li>Interactive analysis of individual observations</li>
</ul>

<p>In short:<br>
Automatic = fast large-scale screening<br>
Manual = detailed investigation of selected candidates</p>

<h3><b>Screenshot</b></h3><hr>

<img src="images/Screenshot_1.png" width="100%">
<img src="images/Screenshot_2.png" width="100%">
<img src="images/Screenshot_3.png" width="100%">
<img src="images/Screenshot_4.png" width="100%">
<img src="images/Screenshot_5.png" width="100%">
<img src="images/Screenshot_6.png" width="100%">
<img src="images/Screenshot_7.png" width="100%">
<img src="images/Screenshot_8.png" width="100%">

## License

MIT License
