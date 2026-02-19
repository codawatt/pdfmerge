# PDF Folder Merger

Simple desktop application that merges multiple PDF files from a folder into a single PDF file.

## Features

* Select input folder
* Select output file
* Choose merge order:
  * Name ascending / descending
  * Date ascending / descending
* One-click merge
* Deterministic local processing (no network usage)

## Tech Stack

* Python
* tkinter (GUI)
* pypdf (PDF merging)
* SOLID principles

## Project Structure

```
src/pdf_merge_app/
  domain/     # business rules, models, use-case
  services/   # filesystem + pypdf implementations
  ui/         # tkinter view + controller
  main.py     # dependency wiring
```

## Run (dev)

```
pip install -r requirements.txt
python -m main.py
```
