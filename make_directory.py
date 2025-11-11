import os
from pathlib import Path

# Verify if the directory exists
directory_path = "./new_directory"

if os.path.exists(directory_path):
    print(f"The directory already exists")
else:
    print("the directory does not exist")

#create the directory (if it does not exist)
path = Path(directory_path)
path.mkdir(parents=True, exist_ok=True) # parents=True creates any necessary parent directories

