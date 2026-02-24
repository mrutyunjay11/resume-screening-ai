# AI-Powered Resume Ranker

A Flask-based application that ranks resumes based on their relevance to a given job description using natural language processing and machine learning techniques.

## Features

- Upload multiple PDF resumes
- Enter job description text
- Rank resumes based on similarity to job description
- View results in a clean, sortable table
- Export results to CSV format
- Built with Python, Flask, SpaCy, and scikit-learn

## Architecture

The application follows a modular architecture with separate concerns:

- `config.py`: Application configuration and settings
- `preprocessing.py`: PDF text extraction and NLP preprocessing
- `ranking.py`: TF-IDF vectorization and cosine similarity calculation
- `app.py`: Flask application with routes and UI logic
- `templates/`: HTML templates for the web interface

## Technical Implementation

- **PDF Processing**: Uses PyMuPDF (fitz) for efficient PDF text extraction
- **NLP Preprocessing**: Uses SpaCy for lemmatization and stopword removal
- **Ranking Algorithm**: Implements TF-IDF vectorization with cosine similarity
- **Scoring**: Returns similarity scores as percentages with 2 decimal precision
- **Web Interface**: Clean, responsive HTML/CSS with minimal JavaScript

## Requirements

- Python 3.7+
- SpaCy English model (`en_core_web_sm`)

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd resume-ranker
   ```

2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Download the SpaCy English model:
   ```
   python -m spacy download en_core_web_sm
   ```

## Usage

1. Run the application:
   ```
   python app.py
   ```

2. Open your browser and navigate to `http://localhost:5000`

3. Upload one or more PDF resumes

4. Enter the job description text

5. Click "Rank Resumes" to see the results

6. Export results to CSV if needed

## How It Works

1. **Text Extraction**: Extracts text from uploaded PDF resumes using PyMuPDF
2. **Preprocessing**: Applies NLP techniques (lemmatization, stopword removal) using SpaCy
3. **Vectorization**: Converts job description and resumes to TF-IDF vectors
4. **Similarity Calculation**: Computes cosine similarity between job description and each resume
5. **Ranking**: Sorts resumes by similarity score in descending order
6. **Presentation**: Displays ranked results in a tabular format with percentage scores

## File Structure

```
resume_ranker/
├── app.py              # Flask application
├── config.py           # Configuration settings
├── preprocessing.py    # Text extraction and preprocessing
├── ranking.py          # Ranking algorithm implementation
├── requirements.txt    # Python dependencies
├── templates/          # HTML templates
│   ├── index.html      # Main upload page
│   └── results.html    # Results display page
└── uploads/            # Directory for uploaded files (created automatically)
```

## License

This project is open-source and available under the MIT License.