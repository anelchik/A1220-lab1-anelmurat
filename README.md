# Receipt Extractor

## Description
This project is a Python application that extracts structured information from receipt images using the OpenAI API. The application processes all receipt images in a specified directory and outputs a JSON object containing the extracted data for each receipt. The extracted fields include the receipt date, total amount, vendor name, and a category (Meals, Transport, Lodging, Office Supplies, Entertainment, or Other). If a field cannot be determined, its value is set to null.

## Setup (macOS)
First, create and activate a virtual environment by running:
`python3 -m venv .venv` and then `source .venv/bin/activate`.

Next, install the required dependencies:
`python -m pip install --upgrade pip`  
`python -m pip install -r requirements.txt`.

Before running the application, set the OpenAI API key as an environment variable:
`export OPENAI_API_KEY="sk-..."`.

## Running the Application
The application can be run using the provided Makefile:
`make run`.

Alternatively, it can be run directly with Python:
`PYTHONPATH=src python -m receiptt.main receipts --print`.

## Output
When the program runs successfully, it prints a single JSON object mapping each receipt filename to its extracted information. If a field cannot be extracted, the value is set to null.


