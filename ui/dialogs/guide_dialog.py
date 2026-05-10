from PySide6.QtWidgets import QDialog, QPushButton, QTextBrowser, QVBoxLayout


class GuideDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Cosmic Listener User Guide")
        self.resize(800, 600)
        layout = QVBoxLayout(self)
        self.guide = QTextBrowser()
        self.guide.setOpenExternalLinks(True)
        self.guide.setHtml("""
            <h1 id="top">Cosmic Listener User Guide</h1>
            <p>
            Welcome to the Cosmic Listener documentation center.
            Here you can find information about configuration, analysis tools,
            exports, statistics and advanced features.
            </p>

            <hr>

            <h2>Index</h2>

            <ul>
                <li><a href="#getting_started">Getting Started</a></li>
                <li><a href="#manual_analysis">Manual Analysis</a></li>
                <li><a href="#automatic_analysis">Automatic Analysis</a></li>
                <li><a href="#statistics">Statistics</a></li>
                <li><a href="#plots">Plots</a></li>
                <li><a href="#signal_detection">Signal Detection</a></li>
                <li><a href="#results">Results</a></li>
                <li><a href="#target">Target</a></li>
                <li><a href="#api">API</a></li>
                <li><a href="#troubleshooting">Troubleshooting</a></li>
                <li><a href="#faq">FAQ</a></li>
            </ul>
            <hr>

            <h2 id="getting_started">Getting Started</h2>

            <p>
            Cosmic Listener is designed to simplify the exploration and analysis
            of large radio signal datasets by combining automatic scanning tools
            with detailed manual inspection features.
            </p>
            <p>
            The application is built around a recommended workflow that helps
            you quickly identify potentially interesting signals while reducing
            the amount of time spent inspecting unimportant data manually.
            </p>
            <h3>Recommended Workflow</h3>
            <ol>
                <li>
                    Start with <b>Automatic Analysis</b> to scan multiple files
                    and detect peaks, anomalies or unusual signal activity.
                </li>
                <li>
                    Review the generated statistics and analysis results to
                    identify the most promising files.
                </li>
                <li>
                    Open selected files in <b>Manual Analysis</b> for a more
                    detailed inspection of the signal structure and frequency data.
                </li>
            </ol>
            <p>
            This workflow allows efficient exploration of large datasets while
            keeping detailed analysis focused only on the most relevant signals.
            </p>
            <p>
            Cosmic Listener can also export statistics and reports, making it
            easier to document discoveries and compare analysis sessions.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="manual_analysis">Manual Analysis</h2>

            <p>
            The <b>Manual Analysis</b> section allows direct inspection and
            processing of local <b>.fil</b> files.
            </p>
            <p>
            You can select either:
            </p>

            <ul>
                <li>A single <b>.fil</b> file</li>
                <li>A folder containing multiple <b>.fil</b> files</li>
            </ul>

            <p>
            After selecting a valid file or directory, the file list is
            automatically loaded into the selection combo box.
            </p>
            <p>
            Once a file is selected, Cosmic Listener starts the analysis process
            and automatically populates the related sections of the application,
            including:
            </p>

            <ul>
                <li>Statistics</li>
                <li>Plots</li>
                <li>Signal Detection</li>
                <li>Viewer</li>
                <li>Target information</li>
            </ul>

            <p>
            This mode is intended for focused inspection of specific observations
            and detailed signal analysis.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="automatic_analysis">Automatic Analysis</h2>

            <p>
            The <b>Automatic Analysis</b> section is designed to quickly scan
            large datasets and identify potentially interesting radio signals
            without requiring manual inspection of every file.
            </p>
            <p>
            Cosmic Listener uses the public APIs provided by
            <b>Breakthrough Listen</b> to search and retrieve observation data.
            A dedicated section later in this guide explains the API system
            in more detail.
            </p>
            <p>
            Only files with the <b>.fil</b> extension are supported for analysis.
            These filterbank files contain radio frequency data collected during
            astronomical observations.
            </p>

            <h3>Search Filters</h3>

            <p>
            Before starting the analysis, you can refine the query using
            different filtering fields available in the interface.
            These filters help reduce the amount of downloaded data and
            focus the analysis on specific targets or observations.
            </p>

            <p>
            Typical filters may include:
            </p>

            <ul>
                <li>Target name</li>
                <li>Telescope</li>
                <li>Frequency range</li>
                <li>Date ranges</li>
                <li>Observation parameters</li>
            </ul>

            <h3>Results</h3>

            <p>
            After the query is executed, the matching observations are loaded
            into the <b>Results</b> tab.
            </p>

            <p>
            From there you can review all matching observations and inspect
            the main information detected for each file.
            </p>

            <p>
            For every analyzed file, the <b>Results</b> tab displays:
            </p>

            <ul>
                <li>Signal detection status</li>
                <li>Signal level</li>
                <li>Detected frequency</li>
                <li>SNR (Signal-to-Noise Ratio)</li>
                <li>Drift rate</li>
                <li>Timestamp information</li>
                <li>Analysis status</li>
            </ul>

            <p>
            These results help identify the most interesting observations
            before proceeding with deeper <b>Manual Analysis</b> section.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="statistics">Statistics</h2>

            <p>
            The <b>Statistics</b> section provides a detailed numerical overview
            of the analyzed <b>.fil</b> dataset.
            </p>

            <p>
            Cosmic Listener generates a complete text report containing both
            global dataset statistics and per-channel analysis information.
            </p>

            <h3>Global Statistics</h3>

            <p>
            The global statistics section summarizes the overall characteristics
            of the loaded observation data.
            </p>
            <p>
            Reported values include:
            </p>
            <ul>
                <li>Dataset shape and dimensions</li>
                <li>Minimum value</li>
                <li>Maximum value</li>
                <li>Mean value</li>
                <li>Standard deviation</li>
                <li>Median value</li>
                <li>Kurtosis</li>
                <li>Skewness</li>
            </ul>
            <p>
            These metrics help evaluate the overall distribution and behavior
            of the recorded signal data.
            </p>

            <h3>Channel Statistics</h3>

            <p>
            Cosmic Listener also generates detailed statistics for individual
            frequency channels.
            </p>
            <p>
            For each analyzed channel, the report includes:
            </p>
            <ul>
                <li>Channel index</li>
                <li>Frequency in MHz</li>
                <li>Mean signal level</li>
                <li>Standard deviation</li>
                <li>Maximum detected value</li>
            </ul>
            <p>
            This information can help identify unusual frequency activity,
            strong peaks or abnormal signal behavior across the observed spectrum.
            </p>
            <p>
            To keep the report readable, the software displays statistics for
            the first 100 channels.
            </p>
            <p>
            For complete channel data, the full statistics dataset can be exported
            from the <b>Export</b> tab in <b>CSV</b> or <b>JSON</b> format.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="plots">Plots</h2>

            <p>
            Cosmic Listener generates multiple graphical visualizations to help
            inspect and understand the structure of the analyzed radio data.
            </p>
            <p>
            These plots provide different perspectives of the observation and
            can help identify anomalies, peaks or unusual signal behavior.
            </p>

            <h3>Waterfall Plot</h3>

            <p>
            The <b>Waterfall Plot</b> displays signal intensity across frequency
            and time.
            </p>
            <p>
            In this visualization:
            </p>

            <ul>
                <li>The horizontal axis represents frequency</li>
                <li>The vertical axis represents time</li>
                <li>Colors represent signal intensity</li>
            </ul>

            <p>
            This plot is useful for identifying narrowband signals, drifting
            signals and persistent frequency activity over time.
            </p>
            <p>
            Clicking the waterfall plot automatically opens an enlarged version
            inside the <b>Viewer</b> tab for more detailed inspection.
            </p>

            <h3>Mean Spectrum</h3>

            <p>
            The <b>Mean Spectrum</b> plot shows the average signal intensity
            across all frequency channels.
            </p>
            <p>
            This visualization helps identify:
            </p>

            <ul>
                <li>Strong frequency peaks</li>
                <li>Persistent narrowband activity</li>
                <li>Frequency regions with unusual power levels</li>
            </ul>

            <p>
            It provides a global overview of the spectral distribution of
            the observation.
            </p>

            <h3>Light Curve</h3>

            <p>
            The <b>Light Curve</b> represents signal intensity variation over time.
            </p>
            <p>
            This plot can help detect:
            </p>

            <ul>
                <li>Temporal fluctuations</li>
                <li>Transient events</li>
                <li>Sudden bursts of activity</li>
                <li>Periodic variations</li>
            </ul>

            <p>
            It is useful for studying how the observed signal evolves during
            the observation period.
            </p>

            <h3>Value Distribution</h3>

            <p>
            The <b>Value Distribution</b> plot displays the statistical distribution
            of signal values within the dataset.
            </p>
            <p>
            This visualization helps evaluate:
            </p>

            <ul>
                <li>Noise distribution</li>
                <li>Signal concentration</li>
                <li>Outliers and extreme values</li>
                <li>Overall dataset behavior</li>
            </ul>

            <p>
            It can be useful for identifying abnormal data patterns or verifying
            the general quality of the observation.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="signal_detection">Signal Detection</h2>

            <p>
            The <b>Signal Detection</b> section allows manual inspection and
            analysis of individual <b>.fil</b> files.
            </p>
            <p>
            This mode is intended for deeper investigation of observations
            previously identified during the automatic analysis workflow.
            </p>

            <h3>Detection Parameters</h3>

            <p>
            Before starting the analysis, you can configure the main detection
            parameters used by Cosmic Listener.
            </p>
            <ul>
                <li>
                    <b>SNR Threshold</b><br>
                    Defines the minimum Signal-to-Noise Ratio required for a
                    signal to be considered significant.
                </li>
                <li>
                    <b>Min Consecutive Channels</b><br>
                    Defines the minimum number of consecutive frequency channels
                    required for a detection to be validated.
                </li>
            </ul>
            <p>
            Adjusting these parameters allows more sensitive or more selective
            signal detection depending on the characteristics of the dataset.
            </p>
            <h3>Analysis Results</h3>
            <p>
            After processing a file, Cosmic Listener generates:
            </p>
            <ul>
                <li>A detailed text report</li>
                <li>A graphical visualization of the detected signal</li>
            </ul>
            <p>
            These outputs help identify unusual activity and support deeper
            inspection of frequency patterns and signal structures.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="results">Results</h2>

            <p>
            The <b>Results</b> section is automatically populated after running
            the <b>Automatic Analysis</b>.
            </p>
            <p>
            Each row represents an analyzed <b>.fil</b> file and provides a quick
            overview of the detected signal characteristics.
            </p>

            <h3>Displayed Information</h3>

            <ul>
                <li>
                    <b>Signal</b><br>
                    Indicates whether a potential signal was detected during
                    the analysis process.
                </li>
                <li>
                    <b>Level</b><br>
                    Represents the intensity level of the detected signal.
                    Higher values may indicate stronger activity.
                </li>
                <li>
                    <b>Frequency</b><br>
                    Displays the frequency associated with the detected signal,
                    expressed in MHz.
                </li>
                <li>
                    <b>SNR</b><br>
                    The Signal-to-Noise Ratio of the detection.
                    Higher SNR values generally indicate more significant signals.
                </li>
                <li>
                    <b>Drift Rate</b><br>
                    Represents the frequency drift of the signal over time.
                    Drift can occur because of Doppler effects or relative motion
                    between the source and the observer.
                </li>
                <li>
                    <b>Timestamp</b><br>
                    Displays the observation or detection time associated with
                    the analyzed file.
                </li>
                <li>
                    <b>Status</b><br>
                    Indicates the current analysis state or processing result
                    for the file.
                </li>
            </ul>

            <p>
            The Results tab is intended to help quickly identify the most
            interesting observations before proceeding with deeper inspection
            inside the <b>Signal Detection</b> section.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="target">Target</h2>

            <p>
            The <b>Target</b> section provides astronomical information and sky
            visualization tools for the currently selected observation target.
            </p>
            <p>
            Cosmic Listener integrates the <b>Aladin Lite</b> sky atlas to allow
            interactive exploration of the observed region directly inside the
            application.
            </p>

            <h3>Aladin Sky Viewer</h3>

            <p>
            Aladin Lite is an interactive astronomical viewer developed by the
            Centre de Données astronomiques de Strasbourg (CDS).
            </p>

            <p>
            The integrated viewer allows:
            </p>

            <ul>
                <li>Visualization of the selected target region</li>
                <li>Interactive sky navigation</li>
                <li>Zoom and pan controls</li>
                <li>Multi-survey astronomical imagery</li>
                <li>Coordinate inspection</li>
            </ul>

            <p>
            The viewer helps place detected signals into their astronomical
            context by showing the observed sky area associated with the dataset.
            </p>

            <h3>Target Information</h3>

            <p>
            When available, Cosmic Listener can display additional information
            related to the selected target or observation, including:
            </p>

            <ul>
                <li>Target name</li>
                <li>Sky coordinates</li>
                <li>Observation metadata</li>
                <li>Astronomical catalog references</li>
            </ul>

            <p>
            This integration simplifies the connection between radio signal
            analysis and astronomical observation data.
            </p>

            <h3>Astronomical Context</h3>

            <p>
            Using the Aladin viewer together with signal analysis tools can help:
            </p>

            <ul>
                <li>Identify the observed sky region</li>
                <li>Compare nearby astronomical objects</li>
                <li>Verify target positioning</li>
                <li>Better understand the origin of observations</li>
            </ul>

            <p>
            The Target section is intended to provide both scientific context
            and a more intuitive visualization of the analyzed observations.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="api">API</h2>

            <p>
            Cosmic Listener uses the public APIs provided by the
            <b>Breakthrough Listen Open Data Archive</b> to search and retrieve
            astronomical observation datasets.
            </p>
            <p>
            The archive backend is based on <b>Flask</b> and <b>MySQL</b> and
            provides access to public radio astronomy observations collected by
            the Breakthrough Listen initiative.
            </p>

            <h3>Available Endpoints</h3>

            <p>
            The platform provides multiple API endpoints for retrieving
            astronomical metadata and observation files.
            </p>
            <p>
            The main endpoints include:
            </p>

            <ul>
                <li>Target lists</li>
                <li>Telescope lists</li>
                <li>File type lists</li>
                <li>Observation queries</li>
                <li>Cadence information</li>
                <li>Diagnostic source searches</li>
            </ul>

            <h3>Query System</h3>

            <p>
            Cosmic Listener primarily relies on the
            <b>api/query-files</b> endpoint to search the archive.
            </p>
            <p>
            The query system supports multiple filtering parameters, including:
            </p>

            <ul>
                <li>Target name</li>
                <li>Telescope selection</li>
                <li>File type filtering</li>
                <li>Right Ascension and Declination</li>
                <li>Search radius</li>
                <li>Frequency ranges</li>
                <li>Observation dates</li>
                <li>Data quality grades</li>
                <li>Minimum and maximum file sizes</li>
            </ul>

            <p>
            These filters allow precise selection of astronomical observations
            before downloading or analyzing data.
            </p>

            <h3>Supported Files</h3>

            <p>
            Cosmic Listener currently supports analysis of
            <b>.fil filterbank files</b>.
            </p>
            <p>
            These files contain radio frequency signal data collected during
            astronomical observations and are commonly used in SETI and
            radio astronomy research.
            </p>

            <h3>Cadence Searches</h3>

            <p>
            The Breakthrough Listen archive also supports
            <b>cadence searches</b>.
            </p>
            <p>
            A cadence is a sequence of observations performed following patterns
            such as <b>ABACAD</b>, where alternating targets are used to help
            distinguish persistent signals from local interference.
            </p>
            <p>
            Cosmic Listener can retrieve cadence-related metadata when available
            through the archive APIs.
            </p>

            <h3>Data Quality</h3>

            <p>
            The archive includes quality indicators for observations.
            </p>
            <p>
            Quality grades are calculated using system temperature measurements
            and are typically classified as:
            </p>

            <ul>
                <li><b>A</b> — Excellent quality</li>
                <li><b>B</b> — Good quality</li>
                <li><b>C</b> — Reduced quality</li>
                <li><b>F</b> — Poor quality</li>
                <li><b>Ungraded</b> — No temperature data available</li>
            </ul>

            <p>
            These quality indicators can help prioritize observations for
            analysis.
            </p>

            <h3>Backend Information</h3>

            <p>
            The original Breakthrough Listen Open Data Archive project is based
            on the open source implementation available at:
            </p>
            <p>
            https://github.com/sxyu/bl-opendata
            </p>
            <p>
            Cosmic Listener uses the public infrastructure and APIs exposed by
            the archive to simplify data exploration and signal analysis.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="troubleshooting">Troubleshooting</h2>

            <h3>No Results Returned</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>The selected filters are too restrictive</li>
                <li>The target name does not exist in the archive</li>
                <li>The API service is temporarily unavailable</li>
            </ul>

            <p>
            Try simplifying the search filters or testing a different target.
            </p>

            <hr>

            <h3>Download Failed</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>Internet connection problems</li>
                <li>The remote archive server is unavailable</li>
                <li>The selected file is no longer accessible</li>
            </ul>

            <p>
            Verify your internet connection and try again later.
            </p>

            <hr>

            <h3>Unsupported File Format</h3>

            <p>
            Cosmic Listener currently supports only <b>.fil</b> filterbank files.
            </p>

            <p>
            Make sure the selected dataset contains valid filterbank data.
            </p>

            <hr>

            <h3>No Signals Detected</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>SNR Threshold is set too high</li>
                <li>Min Consecutive Channels value is too restrictive</li>
                <li>The observation contains mostly noise</li>
                <li>No significant signals are present in the dataset</li>
            </ul>

            <p>
            Try lowering the detection parameters and re-running the analysis.
            </p>

            <hr>

            <h3>Analysis Is Very Slow</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>The selected file is very large</li>
                <li>Insufficient available RAM</li>
                <li>High resolution plotting requires additional processing time</li>
            </ul>

            <p>
            Large astronomical datasets may require significant processing time,
            especially on low-memory systems.
            </p>

            <hr>

            <h3>Plots Are Empty</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>The analysis process failed</li>
                <li>The dataset contains invalid values</li>
                <li>No usable signal data was detected</li>
            </ul>

            <p>
            Try analyzing a different file or repeating the processing step.
            </p>

            <hr>

            <h3>Waterfall Plot Not Displayed</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>The plot generation process was interrupted</li>
                <li>The dataset is corrupted</li>
                <li>System memory limitations prevented rendering</li>
            </ul>

            <p>
            Restart the analysis and verify that the selected file is valid.
            </p>

            <hr>

            <h3>Viewer Tab Remains Empty</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>No plot has been selected</li>
                <li>The selected plot was not generated correctly</li>
                <li>The analysis has not completed yet</li>
            </ul>

            <p>
            Generate the plots again and select the waterfall image to open it
            inside the Viewer tab.
            </p>

            <hr>

            <h3>Application Becomes Unresponsive</h3>

            <p>
            Possible causes:
            </p>

            <ul>
                <li>Very large datasets are being processed</li>
                <li>Insufficient system resources</li>
                <li>Multiple analyses are running simultaneously</li>
            </ul>

            <p>
            Wait for the current operation to complete or restart the application
            if necessary.
            </p>

            <p><a href="#top">Back to Index</a></p>

            <hr>

            <h2 id="faq">FAQ</h2>

            <h3>Which file formats are supported?</h3>

            <p>
            Cosmic Listener currently supports analysis of
            <b>.fil filterbank files</b>.
            </p>

            <hr>

            <h3>Does Cosmic Listener download data automatically?</h3>

            <p>
            Cosmic Listener can retrieve observation metadata and access public
            datasets using the Breakthrough Listen Open Data Archive APIs.
            </p>

            <hr>

            <h3>Can I analyze local files?</h3>

            <p>
            Yes. Local <b>.fil</b> files can be loaded and analyzed inside the
            Signal Detection section.
            </p>

            <hr>

            <h3>What is SNR?</h3>

            <p>
            SNR stands for <b>Signal-to-Noise Ratio</b>. Higher SNR values usually
            indicate stronger and more significant signals.
            </p>

            <hr>

            <h3>What is Drift Rate?</h3>

            <p>
            Drift Rate measures how the signal frequency changes over time.
            This effect may be caused by Doppler shifts or relative motion
            between the source and the observer.
            </p>

            <hr>

            <h3>Why are no signals detected?</h3>

            <p>
            This may happen if the dataset contains only noise or if the
            detection parameters are too restrictive.
            </p>

            <hr>

            <h3>Why are only the first 100 channels shown in Statistics?</h3>

            <p>
            The Statistics report is intentionally limited to improve readability.
            Complete data can be exported in CSV or JSON format from the
            Export tab.
            </p>

            <hr>

            <h3>What is the Waterfall Plot used for?</h3>

            <p>
            The Waterfall Plot visualizes signal intensity over frequency and time,
            helping identify persistent or drifting signals.
            </p>

            <hr>

            <h3>Does Cosmic Listener require an internet connection?</h3>

            <p>
            An internet connection is required for querying the Breakthrough
            Listen archive APIs, but local file analysis can be performed offline.
            </p>

            <p><a href="#top">Back to Index</a></p>





        """)
        btn_close = QPushButton("Close")
        btn_close.clicked.connect(self.accept)
        layout.addWidget(self.guide)
        layout.addWidget(btn_close)
