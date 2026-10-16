import os
from rembg import remove
from PIL import Image
import pillow_avif

product_dir = r'products\images'
if os.path.exists(product_dir):
    for filename in os.listdir(product_dir):
        if filename.endswith('.avif'):
            path = os.path.join(product_dir, filename)
            try:
                print(f"Processing {filename}...")
                input_image = Image.open(path)
                # Remove background (returns RGBA Pillow image)
                output_image = remove(input_image)
                
                # Save as WebP to guarantee transparency works perfectly in all modern browsers
                new_path = path.replace('.avif', '.webp')
                output_image.save(new_path, format='WEBP', quality=95)
                
                # Delete the original avif so we don't have duplicates
                os.remove(path)
                print(f"Success: {filename} -> .webp")
            except Exception as e:
                print(f"Failed to process {filename}: {e}")
