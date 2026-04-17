# Multi-Language OCR

A web-based application for extracting text from images in multiple languages using Optical Character Recognition (OCR). The interface features a modern dark/light theme toggle and real-time image preview with bounding box visualization.

## Features

- **Multi-Language Support**: Extract text from images in various languages
- **Real-Time Preview**: View uploaded images before processing
- **Bounding Box Visualization**: See detected text regions with red rectangular boxes overlaid on the image
- **Confidence Scoring**: Display average confidence percentage for OCR accuracy
- **Drag & Drop Upload**: Easy file upload via drag-and-drop or click-to-browse
- **Theme Toggle**: Switch between dark and light modes with persistent storage
- **Responsive Design**: Mobile-friendly interface that adapts to different screen sizes
- **Processing Indicator**: Loading animation during OCR processing

## Tech Stack

- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python (Flask/Django - inferred from template structure)
- **OCR Engine**: Tesseract or similar multi-language OCR library
- **Image Processing**: PIL/Pillow for Python

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Tesseract OCR engine (for language support)

### Install Tesseract (Required)

**Windows:**
1. Download the installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer and note the installation path (default: `C:\Program Files\Tesseract-OCR`)
3. Add to your Python code or system PATH

**macOS:**
```bash
brew install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr
```

## Installation Steps

### 1. Clone or Navigate to Project
```bash
cd c:\Users\venka\Desktop\major\ project
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected requirements.txt contents:**
```
Flask==2.3.0
Pillow==10.0.0
pytesseract==0.3.10
opencv-python==4.8.0.74
numpy==1.24.0
```

### 5. Configure Tesseract Path (Windows only)

Add to your Flask app:
```python
import pytesseract
pytesseract.pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

### 6. Run the Application

**Windows:**
```bash
python app.py
```

**macOS/Linux:**
```bash
python3 app.py
```

The application will start on `http://localhost:5000`

## Usage Guide

1. **Upload Image**
   - Click the upload box or drag an image file
   - Supported formats: JPG, PNG, BMP, TIFF, GIF

2. **Preview**
   - Image preview appears automatically after selection
   - Click "Extract" button to process

3. **View Results**
   - Extracted text displays in the right panel
   - Detected language shows at the top
   - Confidence score indicates OCR accuracy
   - Image with bounding boxes displays on the left

4. **Theme Toggle**
   - Click the 🌗 button in the top-left
   - Theme preference saves automatically

## Project Structure

```
major project/
├── templates/
│   └── index.html          # Main UI template
├── static/
│   ├── css/               # (Optional) External stylesheets
│   └── uploads/           # Stores processed images
├── app.py                 # Flask backend (to be created)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## API Endpoint

**POST** `/extract` - Submit image for OCR processing

**Response:**
```json
{
  "extracted_text": "Detected text content...",
  "language": "eng",
  "avg_confidence": 95.5,
  "boxes": [[10, 20, 100, 50], ...],
  "image_data": "base64_encoded_image"
}
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Tesseract not found" | Ensure Tesseract is installed and path is configured |
| Port 5000 already in use | Change port in `app.py`: `app.run(port=5001)` |
| Module not found error | Activate virtual environment and reinstall dependencies |
| Blank extraction results | Check image quality and language configuration |

## Performance Tips

- Resize large images (recommended: <4MB before upload)
- Use high-contrast, clear images for better accuracy
- Supported languages: 100+ (via Tesseract language packs)

## Future Enhancements

- [ ] Batch processing for multiple images
- [ ] Language auto-detection
- [ ] Text export to PDF/DOCX
- [ ] Real-time language selection
- [ ] OCR history/recent uploads

## License

MIT License

---

**Need Help?** Check the Tesseract documentation: https://github.com/UB-Mannheim/tesseract/wiki
