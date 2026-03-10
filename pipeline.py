import os
import json
import csv
import argparse
from PIL import Image

def clean_text(text):
    """Basic text cleaning."""
    if not text:
        return ""
    return " ".join(text.split()).strip()

def create_jsonl(image_dir, caption_file, output_file):
    """
    Creates a JSONL file from images and a caption file.
    Assumes caption_file is a CSV with columns: image_name, caption
    """
    data = []
    
    # Check if caption file exists
    if not os.path.exists(caption_file):
        print(f"Error: Caption file {caption_file} not found.")
        return

    # Read captions
    captions = {}
    with open(caption_file, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            img_name = row.get('image_name')
            caption = row.get('caption')
            if img_name and caption:
                captions[img_name] = clean_text(caption)

    # Process images in directory
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    images = [f for f in os.listdir(image_dir) if f.lower().endswith(valid_extensions)]
    
    count = 0
    with open(output_file, 'w', encoding='utf-8') as f_out:
        for img_name in images:
            if img_name in captions:
                # Constructing a common VLM format (conversational style)
                entry = {
                    "id": count,
                    "image": os.path.join(image_dir, img_name),
                    "conversations": [
                        {
                            "from": "human",
                            "value": "<image>\nWhat is in this image?"
                        },
                        {
                            "from": "gpt",
                            "value": captions[img_name]
                        }
                    ]
                }
                f_out.write(json.dumps(entry) + '\n')
                count += 1
            else:
                print(f"Warning: No caption found for {img_name}")

    print(f"Successfully created {output_file} with {count} entries.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Image-Caption to JSONL Pipeline")
    parser.add_argument("--image_dir", type=str, default="images", help="Path to images directory")
    parser.add_argument("--caption_file", type=str, default="captions.csv", help="Path to captions CSV")
    parser.add_argument("--output", type=str, default="dataset.jsonl", help="Output JSONL path")
    
    args = parser.parse_args()
    
    # Create output directory if it doesn't exist (if output includes a path)
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    create_jsonl(args.image_dir, args.caption_file, args.output)
