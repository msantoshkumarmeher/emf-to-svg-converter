# EMF to SVG Converter

This project converts all .emf files in the images folder to .svg files with serial names.

Default output naming:
- img1.svg
- img2.svg
- img3.svg
- ...

## Requirements

- Windows 10 or Windows 11
- Python 3.10 or newer
- Inkscape (used by the script for EMF to SVG conversion)

## 1) Install Inkscape

Option A: Install with winget (recommended)

    winget install --id Inkscape.Inkscape -e --accept-source-agreements --accept-package-agreements

Option B: Download and install manually
- Go to https://inkscape.org/
- Install Inkscape

## 2) Open project folder

Open this folder in terminal:

    c:\Users\santo\OneDrive\Desktop\emftosvg

## 3) Create and activate Python virtual environment

Create venv:

    py -m venv .venv

Activate venv in PowerShell:

    .\.venv\Scripts\Activate.ps1

If PowerShell blocks activation, run this once in the current terminal:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

Then activate again:

    .\.venv\Scripts\Activate.ps1

## 4) Run the converter

Place .emf files in the images folder, then run:

    .\.venv\Scripts\python.exe emf_to_svg.py

The script will create .svg files in the same images folder using serial names.

## Common commands

Run with defaults:

    .\.venv\Scripts\python.exe emf_to_svg.py

Choose a custom prefix:

    .\.venv\Scripts\python.exe emf_to_svg.py --prefix image_

Start numbering from a custom value:

    .\.venv\Scripts\python.exe emf_to_svg.py --start 100

Use zero padding (for example image_001):

    .\.venv\Scripts\python.exe emf_to_svg.py --prefix image_ --digits 3

Specify a custom input or output folder:

    .\.venv\Scripts\python.exe emf_to_svg.py --input-dir images --output-dir images

Specify Inkscape path manually if auto-detect fails:

    .\.venv\Scripts\python.exe emf_to_svg.py --inkscape "C:\Program Files\Inkscape\bin\inkscape.exe"

## Troubleshooting

1. Error: Could not find Inkscape executable
- Install Inkscape, or run with --inkscape and full path to inkscape.exe.

2. No files converted
- Make sure .emf files are inside the images folder.

3. Permission error in PowerShell for activation
- Use:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

4. Re-run conversion after deleting old .svg files
- Optional cleanup command:

    Remove-Item .\images\*.svg
