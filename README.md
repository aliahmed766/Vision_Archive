# Vision Archive 📸

**Vision Archive** is a high-end, professional data management system designed to streamline the process of building image-caption datasets. It provides a seamless interface for archiving images and descriptions directly into a standardized dataset format (JSONL) used for training Vision-Language Models (VLMs).

## ✨ Key Features
- **Professional Dashboard**: A sleek, glassmorphic web interface for easy data entry.
- **Secure Image Vault**: Automatically saves uploaded images with unique UUIDs to prevent collisions.
- **Master Archive Generation**: Appends new submissions to a master `dataset.jsonl` in real-time.
- **Batch Pipeline**: Includes a CLI utility (`pipeline.py`) for processing existing bulk folders and CSV metadata.

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed, then install the required libraries:
```bash
pip install streamlit pillow
```

### 2. Launching the Dashboard
Start the professional archiving interface:
```bash
streamlit run app.py
```
Open your browser to `http://localhost:8501`.

### 3. Using the Batch Pipeline
To process a folder of images and a CSV file locally:
```bash
python pipeline.py --image_dir images --caption_file sample_captions.csv --output dataset.jsonl
```

## 📁 Project Structure
- `app.py`: The professional Streamlit dashboard.
- `pipeline.py`: Core batch processing engine.
- `dataset.jsonl`: The master archive file (Automatically generated).
- `images/`: The secure vault for all archived media.
- `sample_captions.csv`: Metadata registry for batch imports.

---
*Built for Secure Vision Data Management.*
