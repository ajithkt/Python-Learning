import zipfile
import pathlib

def compress_files_to_zip(input_file_paths, output_zip_path):
    dest_path = pathlib.Path(output_zip_path + "/compressed.zip")
    print(dest_path)
    with zipfile.ZipFile(dest_path, 'w') as zipf:
        for filepath in input_file_paths:
            filename=pathlib.Path(filepath).name
            print(filepath)
            print(filename)
            zipf.write(filepath,arcname=filename)


if __name__ == "__main__":
    compress_files_to_zip(["main.py", "parsers.py"], "OUTPUT")