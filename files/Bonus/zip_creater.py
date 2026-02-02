import zipfile
import pathlib

def make_archive(filepaths, folder):
    folder_path = pathlib.Path(folder, "compressed.Zip")
    with zipfile.ZipFile(folder_path, "w") as archive:
        for filepath in filepaths:
            archive.write(filepath)


if __name__ == "__main__":
    make_archive(["Bonus6.py", "bonus9.py"], "Bonus")
