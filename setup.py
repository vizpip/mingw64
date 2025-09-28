import zipfile
import os
import pathlib
import sys

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
import mingw64.splitter as splitter

def get_directory_path(__file__in, up_directories=0):
    return str(pathlib.Path(__file__in).parents[up_directories].resolve()).replace("\\", "/")

def delete_file(file: str):
    if os.path.exists(file):
        os.remove(file)

def unzip_file(zip_file_path: str, destination_folder: str, delete_zip=False):
    with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
        zip_ref.extractall(destination_folder)

    if delete_zip:
        delete_file(zip_file_path)


if __name__ == "__main__":
    zip_file_path = get_directory_path(__file__) + "/mingw64.zip"

    splitter.reassemble_file(zip_file_path)

    unzip_file(
        zip_file_path=zip_file_path, 
        destination_folder=get_directory_path(__file__) + "/mingw64",
        delete_zip=False)