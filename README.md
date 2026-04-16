# Manga to CBZ Converter

A high-performance Python script that converts manga image folders into CBZ (Comic Book Archive) files with parallel processing support.

## What is CBZ?

CBZ is a popular archive format for storing comic books and manga. It's essentially a ZIP file containing images in a specific order, allowing easy viewing with any comic book reader application. CBZ files are widely supported by e-readers, mobile apps, and comic viewers.

## Features

- ✅ **Parallel Processing**: Utilizes multi-threading for fast conversion (up to 6 concurrent threads)
- ✅ **Natural Sorting**: Intelligently sorts images (1.jpg < 02.jpg < 10.jpg) instead of alphabetical sorting
- ✅ **Nested Folder Support**: Handles manga with images in subfolders
- ✅ **Smart Skip**: Automatically skips already converted folders to avoid re-processing
- ✅ **Logging**: Tracks all operations in a `manga_converter.log` file
- ✅ **Progress Bar**: Real-time conversion progress display
- ✅ **Error Handling**: Recovers gracefully from failures without leaving incomplete CBZ files

## Requirements

- Python 3.6+
- `tqdm` library (for progress bar)

## Installation

1. **Download the script** and place it in your working directory:
   ```
   c:\rdt\toCBZ.py
   ```

2. **Install dependencies**:
   ```powershell
   pip install tqdm
   ```

## Usage

### Basic Setup

1. **Organize your manga folders** in the same directory as the script with the following structure:
   ```
   c:\rdt\
   ├── toCBZ.py
   ├── Manga Title 1/
   │   ├── 001.jpg
   │   ├── 002.jpg
   │   └── 003.jpg
   ├── Manga Title 2/
   │   ├── chapter 1/
   │   │   ├── 001.jpg
   │   │   └── 002.jpg
   │   └── chapter 2/
   │       ├── 001.jpg
   │       └── 002.jpg
   └── ...
   ```

2. **Run the script**:
   ```powershell
   python toCBZ.py
   ```

3. **Check the output**:
   - Converted CBZ files appear in `c:\rdt\CBZ_Output\`
   - Original manga folders are automatically deleted after successful conversion
   - A progress bar shows conversion status
   - Summary statistics are displayed when complete

### Example Output

```
==================================================
Manga to CBZ Converter (Parallel)
==================================================
Source: C:\rdt
Output: C:\rdt\CBZ_Output

Found 3 folders. Processing...

Converting: 100%|████████████| 3/3 [00:05<00:00, 1.67it/s]

==================================================
Conversion Summary:
==================================================
✅ Processed: 3 | ℹ️ Skipped: 0 | ❌ Errors: 0
📂 Output: C:\rdt\CBZ_Output
```

## How It Works

1. **Scans** the script directory for subdirectories (manga folders)
2. **Collects** all image files from each folder (including subfolders)
3. **Sorts** files using natural order (respects numeric sequence)
4. **Compresses** files into a single CBZ archive with zero compression (fastest processing)
5. **Deletes** the original manga folder after successful conversion
6. **Logs** all operations for troubleshooting

## Logging

All operations are logged to `manga_converter.log` in the same directory as the script. This includes:
- When the script starts/stops
- Details of each conversion attempt
- Error messages for failed conversions

View the log file to troubleshoot issues:
```powershell
Get-Content manga_converter.log
```

## Configuration

You can modify the following parameters in the script:

| Parameter | Location | Purpose |
|-----------|----------|---------|
| `max_workers` | Line ~68 | Number of parallel threads (default: 6, set to CPU core count) |
| `compresslevel` | Line ~58 | ZIP compression level (0=no compression/fastest, 9=max compression) |
| `output_dir` | Line ~65 | Where CBZ files are saved (default: `CBZ_Output`) |

### Example: Use 4 threads instead of 6

Edit line ~68:
```python
with ThreadPoolExecutor(max_workers=4) as executor:
```

### Example: Enable compression for smaller file sizes

Edit line ~58:
```python
with zipfile.ZipFile(cbz_filepath, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
```

## System Requirements

- **Recommended**: 4+ CPU cores (the script uses 6 threads optimized for Ryzen 5 4600H)
- **Storage**: Enough free space for CBZ files (roughly same size as original folders, or smaller with compression)
- **Memory**: Minimal impact (processes one file at a time)

## Troubleshooting

### "No manga folders found!"
- Ensure manga folders are in the **same directory** as the script
- The script ignores `CBZ_Output` folder, so don't put manga folders there

### Files aren't being converted
- Check if a CBZ file with that name already exists in `CBZ_Output/` (the script skips existing files)
- Delete it manually to re-process: `Remove-Item c:\rdt\CBZ_Output\folder_name.cbz`

### Conversion is slow
- Reduce `max_workers` if system is overloaded
- Enable compression (`compresslevel=9`) may take longer but produces smaller files

### Errors during conversion
- Check `manga_converter.log` for detailed error messages
- Ensure all image files are in supported formats (JPG, PNG, GIF, etc.)
- Verify you have write permissions in the script directory

## Supported Image Formats

Any format supported by the ZIP archive:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- WEBP (.webp)
- BMP (.bmp)
- And more

## Performance

On a Ryzen 5 4600H with 6 parallel threads:
- Typical conversion speed: 1-2 folders per second
- 100 manga folders: ~50-100 seconds depending on file sizes

## Safety

- ⚠️ **Original folders are deleted** after successful conversion
- The script verifies CBZ creation before deletion
- If conversion fails, the incomplete CBZ is removed and the original folder is kept
- Always test with a few folders first before bulk conversion

## License & Credits

- Uses Python's built-in `zipfile`, `shutil`, `os`, and `re` modules
- Progress bar via `tqdm` library

---

**Last Updated**: April 2026
