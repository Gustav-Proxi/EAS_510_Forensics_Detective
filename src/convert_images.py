# =============================================================================
# OPTIMIZED FOR EFFICIENCY ON MACOS
# =============================================================================
# This script has been optimized to use parallel processing (multiprocessing)
# to accelerate the conversion of thousands of PDF files to images. It will
# utilize all available CPU cores to perform these tasks simultaneously.
# =============================================================================

import os
import numpy as np
from PIL import Image
from multiprocessing import Pool, cpu_count
from config import *

def convert_pdf_to_image_worker(pdf_path):
    """
    Worker function to convert a single PDF to an image.
    Now takes the full path as an argument for easier mapping.
    """
    folder_name = os.path.basename(os.path.dirname(pdf_path))
    filename = os.path.basename(pdf_path)
    img_folder = os.path.join(IMAGE_DIR, folder_name)
    output_path = os.path.join(img_folder, filename.replace('.pdf', '.png'))
    width = BINARY_IMAGE_WIDTH

    try:
        with open(pdf_path, 'rb') as f:
            pdf_bytes = f.read()
        num_pixels = len(pdf_bytes)
        height = (num_pixels // width) + 1
        image_array = np.array(list(pdf_bytes)).astype(np.uint8)
        padded_array = np.pad(image_array, (0, width * height - num_pixels), 'constant')
        reshaped_array = padded_array.reshape((height, width))
        img = Image.fromarray(reshaped_array, 'L')
        img.save(output_path)
    except Exception as e:
        print(f"Could not convert {filename}: {e}")


def main():
    """
    Main function for the image conversion stage. Now parallelized.
    """
    # Check whether EVERY class folder already contains converted images.
    all_present = True
    for folder_name in LABEL_MAP.keys():
        img_folder = os.path.join(IMAGE_DIR, folder_name)
        if not os.path.exists(img_folder) or not os.listdir(img_folder):
            all_present = False
            break

    if all_present:
        print(f"✅ Found existing image data for all classes. Skipping image conversion.")
        return

    print("-> No existing image data found, starting conversion process...")
    
    # 1. Collect a list of all PDF file paths to be converted.
    all_pdf_paths = []
    for folder_name in LABEL_MAP.keys():
        pdf_folder = os.path.join(DATA_DIR, folder_name)
        img_folder = os.path.join(IMAGE_DIR, folder_name)
        
        if not os.path.exists(pdf_folder) or not os.listdir(pdf_folder):
            continue
        
        os.makedirs(img_folder, exist_ok=True)
        for filename in os.listdir(pdf_folder):
            if filename.endswith('.pdf'):
                all_pdf_paths.append(os.path.join(pdf_folder, filename))

    if not all_pdf_paths:
        print("⚠️ No PDFs found to convert.")
        return

    # 2. Use a process pool to convert all files in parallel.
    print(f"-> Converting {len(all_pdf_paths)} PDFs to images using {cpu_count()} CPU cores...")
    with Pool(processes=cpu_count()) as pool:
        pool.map(convert_pdf_to_image_worker, all_pdf_paths)

    print("\n✅ Image conversion stage complete.")

if __name__ == '__main__':
    main()

