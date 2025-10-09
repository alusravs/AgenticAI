from kaggle.api.kaggle_api_extended import KaggleApi
import os
import zipfile
from tqdm import tqdm  # for progress bar

# Initialize and authenticate API
api = KaggleApi()
api.authenticate()

# Competition name
competition = 'brain-to-text-25'
download_path = './brain-to-text-data'

# Create folder if it doesn't exist
os.makedirs(download_path, exist_ok=True)

# Get list of files in competition
files = api.competition_list_files(competition).files

print(f"Found {len(files)} files. Downloading to '{download_path}'...")

# Download each file with progress
for file in tqdm(files, desc="Downloading files"):
    file_path = os.path.join(download_path, file.name)
    if not os.path.exists(file_path):
        api.competition_download_file(competition, file.name, path=download_path, force=False)

# Optional: unzip downloaded zip files
for file in os.listdir(download_path):
    if file.endswith('.zip'):
        zip_path = os.path.join(download_path, file)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(download_path)
        os.remove(zip_path)  # remove zip after extraction

print("All files downloaded and extracted successfully!")
