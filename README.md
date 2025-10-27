# PDFSign

A command-line tool for digitally signing PDF documents using a PKCS#12 certificate and a signature image.

## Prerequisites

- Python 3.x

## Setup and Installation

Follow these steps to set up the project environment.

### 1. Create a Python Virtual Environment

From the project's root directory, create and activate a virtual environment. This keeps your project dependencies isolated.

```bash
# Create a virtual environment named 'venv'
python -m venv venv

# Activate the environment
# On Windows:
.\venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Requirements

With the virtual environment activated, install the necessary Python packages from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

## Building the Executable for Windows

You can package the application into a single standalone executable (`.exe`) for Windows using `PyInstaller`.

### 3. Use PyInstaller to Create the Executable

Run the following command in your terminal:

```bash
pyinstaller --onefile .\main.py
```

This command will create `build` and `dist` directories. Your executable, `main.exe`, will be located inside the `dist` folder.

## How to Use

### 4. Run the Executable

Place the generated `main.exe` from the `dist` folder into a directory. In that same directory, you must also have:
- Your certificate file (e.g., `certificate.p12` or `certificate.pfx`).
- Your handwritten signature image file, named exactly `signature.png`.

Then, drag and drop the pdf to be sigend on the main.exe, enter the passphrase from your certificate. The pdf gets signed and saved.