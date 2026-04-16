import os
import zipfile
import shutil
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

import logging
from datetime import datetime

# Configure logging (add this right after other imports)
logging.basicConfig(
    filename='manga_converter.log', 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logging.info("==== Script Started ====")

def natural_sort_key(s):
    """Natural sorting for files (1.jpg < 02.jpg < 10.jpg)."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def process_folder(folder_name, script_dir, output_dir):
    """Process a single folder into CBZ (now thread-safe)."""
    folder_path = os.path.join(script_dir, folder_name)
    cbz_filepath = os.path.join(output_dir, f"{folder_name}.cbz")

    if os.path.exists(cbz_filepath):
        return "skipped", folder_name

    try:
        # Collect and sort files naturally
        file_list = []
        for root, _, files in os.walk(folder_path):
            for file in files:
                file_list.append(os.path.join(root, file))
        file_list.sort(key=lambda x: natural_sort_key(os.path.basename(x)))

        if not file_list:
            return "error", folder_name

        # Create CBZ
        with zipfile.ZipFile(cbz_filepath, 'w', zipfile.ZIP_DEFLATED, compresslevel=0) as zipf:
            for file_path in file_list:
                arcname = os.path.relpath(file_path, folder_path)
                zipf.write(file_path, arcname)

        # Delete original folder (optional)
        shutil.rmtree(folder_path)
        return "processed", folder_name

    except Exception as e:
        if os.path.exists(cbz_filepath):
            os.remove(cbz_filepath)
        return "error", folder_name

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(script_dir, "CBZ_Output")
    os.makedirs(output_dir, exist_ok=True)

    print("=" * 50)
    print(f"Manga to CBZ Converter (Parallel)")
    print("=" * 50)
    print(f"Source: {script_dir}\nOutput: {output_dir}\n")

    folders = [f for f in os.listdir(script_dir) 
               if os.path.isdir(os.path.join(script_dir, f)) and f != "CBZ_Output"]
    if not folders:
        print("❌ No manga folders found!")
        return

    print(f"Found {len(folders)} folders. Processing...\n")

    # Parallel processing with ThreadPool (max 6 workers for Ryzen 5 4600H)
    processed = 0
    skipped = 0
    errors = 0

    with ThreadPoolExecutor(max_workers=6) as executor:  # 6 threads (1 per core)
        futures = [
            executor.submit(process_folder, folder, script_dir, output_dir) 
            for folder in folders
        ]

        # Progress bar
        with tqdm(total=len(folders), desc="Converting", unit="folder") as pbar:
            for future in as_completed(futures):
                status, folder_name = future.result()
                if status == "processed":
                    processed += 1
                elif status == "skipped":
                    skipped += 1
                else:
                    errors += 1
                pbar.update(1)

    # Summary
    print("\n" + "=" * 50)
    print("Conversion Summary:")
    print("=" * 50)
    print(f"✅ Processed: {processed} | ℹ️ Skipped: {skipped} | ❌ Errors: {errors}")
    print(f"📂 Output: {output_dir}")

if __name__ == "__main__":
    main()