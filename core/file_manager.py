import os


def get_fil_files(folder):
    files = [f for f in os.listdir(folder) if f.lower().endswith(".fil")]
    files.sort()
    return files
