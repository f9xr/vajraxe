import os
from PIL import Image, ImageEnhance
import pillow_avif

def enhance_image(img_path):
    try:
        img = Image.open(img_path)
        # Increase contrast
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.15)
        # Increase sharpness
        enhancer = ImageEnhance.Sharpness(img)
        img = enhancer.enhance(1.2)
        
        # Save back
        if img_path.endswith('.avif'):
            img.save(img_path, format='AVIF', quality=90)
        return True
    except Exception as e:
        print(f"Error processing {img_path}: {e}")
        return False

# Convert logo and watch to webp
for file in ['logo.png', 'watch.png']:
    try:
        if os.path.exists(file):
            img = Image.open(file)
            webp_name = file.replace('.png', '.webp')
            img.save(webp_name, format='WEBP', quality=95)
            print(f"Converted {file} to {webp_name}")
    except Exception as e:
        print(f"Error converting {file}: {e}")

# Enhance avif products
product_dir = r'products\images'
if os.path.exists(product_dir):
    for filename in os.listdir(product_dir):
        if filename.endswith('.avif'):
            path = os.path.join(product_dir, filename)
            enhance_image(path)
            print(f"Enhanced {filename}")
