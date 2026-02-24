"""Text preprocessing module for Resume Ranker."""

import PyPDF2
import re
from typing import List


class TextPreprocessor:
    """Handles text extraction from PDFs and preprocessing with regex and predefined stopwords."""
    
    def __init__(self):
        """Initialize the text preprocessor with predefined stopwords."""
        self.stop_words = {
            'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your', 
            'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', 
            'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them', 'their', 
            'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', 
            'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 
            'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 
            'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 
            'at', 'by', 'for', 'with', 'through', 'during', 'before', 'after', 'above', 
            'below', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 
            'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 
            'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 
            'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 
            'very', 's', 't', 'can', 'will', 'just', 'don', 'should', 'now'
        }
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF file using PyPDF2.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Extracted text content from PDF
        """
        text = ""
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    
    def preprocess_text(self, text: str) -> str:
        """Preprocess text using regex for tokenization and predefined stopwords.
        
        Args:
            text: Raw text to preprocess
            
        Returns:
            Preprocessed text with lemmatization and stopword removal
        """
        # Convert to lowercase
        text = text.lower()
        
        # Tokenize using regex (only alphabetic tokens)
        tokens = re.findall(r'[a-z]+', text)
        
        # Remove stopwords and join
        filtered_tokens = [token for token in tokens if token not in self.stop_words]
        
        return " ".join(filtered_tokens)
    
    def process_resume(self, pdf_path: str) -> str:
        """Process a resume PDF file completely.
        
        Args:
            pdf_path: Path to the resume PDF file
            
        Returns:
            Preprocessed text from the resume
        """
        raw_text = self.extract_text_from_pdf(pdf_path)
        processed_text = self.preprocess_text(raw_text)
        return processed_text