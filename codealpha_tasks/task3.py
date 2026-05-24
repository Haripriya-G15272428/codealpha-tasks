import os
import shutil

# Source folder path
source_folder = "source"

# Destination folder path
destination_folder = "destination"

# Create destination folder if it does not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Loop through all files in source folder
for file in os.listdir(source_folder):

    # Check if file ends with .jpg
    if file.endswith(".jpg"):

        # Full file path
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        # Move file
        shutil.move(source_path, destination_path)

        print(f"Moved: {file}")

print("All JPG files moved successfully!")