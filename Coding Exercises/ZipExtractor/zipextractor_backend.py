import zipfile

def zip_extractor(ziparhive, destdir):
    with zipfile.ZipFile(ziparhive, 'r') as archive:
        archive.extractall(destdir)


if __name__ == "__main__":
    zip_extractor("/Users/ajithkt/Desktop/FingurePrint.jpg.zip","/Users/ajithkt/Desktop/Python Learning/TEST")