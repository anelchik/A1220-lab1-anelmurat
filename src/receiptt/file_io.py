# file_io.py
'''
File I/O utilities for receipt processing.
Provides functions to encode files in base64 and list files in a directory.
'''
import os
import base64

def encode_file(path):
    '''
    Encode the file at the given path to a base64 string.
    Args:
        path (str): Path to the file to be encoded.
    Returns:
        str: Base64-encoded string of the file's contents.
    Raises:
        OSError: If the file cannot be read.
    '''
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def list_files(dirpath):
    '''
    List all files in the given directory.
    Args:
        dirpath (str): Path to the directory.
    Yields: 
        tuple: (filename, full_path) for each file in the directory.
    Raises:
        OSError: If the directory cannot be accessed.
    '''
    for name in os.listdir(dirpath):
        path = os.path.join(dirpath, name)
        if os.path.isfile(path):
            yield name, path

