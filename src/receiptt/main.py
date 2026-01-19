# main.py
import json
import argparse
from . import file_io as io_mod
from . import gpt

def process_directory(dirpath):
    '''
    Process all receipt images in the given directory and extract information using GPT.  This function iterates over all receipt image files in the specified
    directory, encodes each image in base64 format, sends it to the GPT-based
    extraction function, and collects the extracted information into a
    dictionary.
    Args: 
        dirpath (str): Path to the directory containing receipt image files.
    Returns:
        dict: A dictionary where keys are filenames and values are the extracted receipt information.
    Raises: 
        OSError: If there is an issue accessing files in the directory.
        ValueError: If the GPT extraction fails for any image.

    '''
    results = {}
    for name, path in io_mod.list_files(dirpath):
        image_b64 = io_mod.encode_file(path)
        data = gpt.extract_receipt_info(image_b64)
        results[name] = data
    return results

def main():
    '''
    Main function to parse arguments and process the directory.    
    Parses command-line arguments to get the directory path and an optional
    flag to print the results. It then calls the process_directory function and
    prints the extracted data in JSON format if the print flag is set.
    Args:
        None
    Returns:
        None    
    Raises:
        None 

    '''
    parser = argparse.ArgumentParser()
    parser.add_argument("dirpath")
    parser.add_argument("--print", action="store_true")
    args = parser.parse_args()

    data = process_directory(args.dirpath)
    if args.print:
        print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()

