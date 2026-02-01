echtzeitsignalverarbeitung/README.md
```

```echtzeitsignalverarbeitung/README.md
# Echtzeitsignalverarbeitung (Real-Time Signal Processing)

This is a Python application for real-time signal processing using audio input. It features a PyQt5-based GUI that visualizes audio data in both time domain (PCM) and frequency domain (FFT), and includes a DTMF (Dual-Tone Multi-Frequency) tone detection feature that identifies phone keypad tones (digits 0-9, *, #).

## Prerequisites

- Windows 10 or 11
- Python 3.11 - 3.13 (specified in `.python-version`)
- A microphone or audio input device

## Installation Guide for Windows

### Step 1: Install uv

**uv** is an extremely fast Python package manager and resolver written in Rust. It replaces `pip` and `virtualenv` with a much faster and more reliable solution.

#### Option A: Using PowerShell (Recommended)

Open PowerShell and run:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### Option B: Using winget

If you have Windows Package Manager (winget) installed:

```powershell
winget install --id=astral-sh.uv -e
```

#### Option C: Using pip (if you already have Python installed)

```powershell
pip install uv
```

#### Verify Installation

After installation, close and reopen your terminal, then verify uv is installed:

```powershell
uv --version
```

You should see something like: `uv 0.5.x (commit ...)`

---

### Step 2: Clone or Download the Project

Navigate to your desired project folder:

```powershell
cd C:\Users\YourUsername\Documents
```

If using git:

```powershell
git clone <repository-url>
cd echtzeitsignalverarbeitung
```

Or simply extract the project ZIP file and navigate to the folder in your terminal.

---

### Step 3: Sync Dependencies

The project uses `pyproject.toml` to define all required dependencies. To install them:

```powershell
uv sync
```

This command will:
- Create a virtual environment (`.venv`) if it doesn't exist
- Install all dependencies listed in `pyproject.toml`
- Create a `uv.lock` file to lock dependency versions

#### What gets installed:

| Package | Version | Purpose |
|---------|---------|---------|
| PyQt5 | latest | GUI framework |
| PyQt5-Qt5 | 5.15.2 | Qt5 binaries |
| PyAudio | latest | Audio input/output |
| NumPy | latest | Numerical computations |
| PyQtGraph | 0.12.0 | Real-time plotting |
| Matplotlib | latest | Additional plotting |

---

### Step 4: Running the Application

Once dependencies are synced, you can run the application with:

```powershell
uv run go.py
```

This command:
- Activates the virtual environment automatically
- Runs the `go.py` script
- Handles all Python path resolution

---

## Troubleshooting

### Issue: "uv is not recognized as a cmdlet"

**Solution**: The uv executable is not in your PATH. Either:
- Restart your terminal/PowerShell
- Add `%USERPROFILE%\.cargo\bin` to your system PATH environment variable

### Issue: PyAudio installation fails

**Solution**: PyAudio requires Microsoft C++ Build Tools on Windows.

1. Download and install [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
2. Select "Desktop development with C++" workload
3. Retry `uv sync`

Alternatively, you can install a pre-built wheel:

```powershell
# Download a pre-built wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
# Then install it manually:
uv pip install path\to\PyAudio‑0.2.11‑cp311‑cp311‑win_amd64.whl
```

### Issue: "No module named PyQt5" or similar

**Solution**: Ensure you've run `uv sync` at least once. If issues persist:

```powershell
uv pip install pyqt5 pyqt5-qt5==5.15.2 pyaudio numpy pyqtgraph==0.12.0 matplotlib
```

### Issue: No audio input detected

**Solution**: 
- Check your microphone is properly connected
- Ensure Windows has granted microphone permissions to your terminal/IDE
- Check the default recording device in Windows Sound Settings

---

## Project Structure

```
echtzeitsignalverarbeitung/
├── go.py              # Main application entry point
├── SWHear.py          # Audio capture and FFT processing class
├── ui_main.py         # Generated PyQt5 UI code
├── ui_main.ui         # Qt Designer UI file (source)
├── ui_convert.py      # UI conversion utility
├── aufgabe1.py        # Additional exercise/task file
├── pyproject.toml     # Project dependencies and metadata
├── uv.lock            # Locked dependency versions
├── .python-version    # Python version specification
└── README.md          # This file
```

---

## Usage

Once running, the application displays:
- **Left side**: Audio level indicator
- **Top right**: FFT (frequency domain) visualization
- **Bottom right**: PCM (time domain) waveform
- **Bottom**: DTMF keypad (0-9, *, #) that highlights when corresponding tones are detected

To test the DTMF detection:
1. Play DTMF tones (e.g., from a phone dialer app or online DTMF generator)
2. Watch the corresponding number light up in green when detected
