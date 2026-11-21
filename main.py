#Path is useful for manipulating files and directories and is recommended
from pathlib import Path
#shutil is important for moving files from one directory to another
import shutil
#import os 
directory = Path(r"C:\Users\philc\onedrive\desktop\messy")#it locatess the location of the directory to be organized
dest_dir = directory / "images"
dest_dir.mkdir(exist_ok=True)

for item in directory.iterdir():# this iterates through the directory contents then prints them
    print(item.name)

files = [item.name for item in directory.iterdir() if item.is_file()]# this filters through the directory to only show files

txt_files = list(directory.glob("*.txt"))# this filters through the directory to only show files with the entered extension 
for txt_file in txt_files:
    shutil.move(txt_file, dest_dir / txt_file.name)# this iterates all files with given extension then moves them to the destination directory


#contents = os.listdir(r"C:\Users\philc\onedrive\desktop\messy")
#print(contents)


#from os import listdir
#from os.path import isfile, join
#onlyfiles = [f for f in listdir(r"C:\Users\philc\onedrive\desktop\messy") if isfile(join(r"C:\Users\philc\onedrive\desktop\messy", f))]