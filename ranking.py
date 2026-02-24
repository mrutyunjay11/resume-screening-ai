"""Ranking module for Resume Ranker using TF-IDF and cosine similarity."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import List, Tuple


class ResumeRanker:
    """Handles resume ranking based on job description using TF-IDF and cosine similarity."""
    
    def __init__(self):
        """Initialize the resume ranker."""
        self.vectorizer = TfidfVectorizer()
    
    def calculate_similarity(self, job_description: str, resume_texts: List[str]) -> List[Tuple[str, float]]:
        """Calculate similarity scores between job description and resumes.
        
        Args:
            job_description: The job description text
            resume_texts: List of preprocessed resume texts
            
        Returns:
            List of tuples containing (resume_index, similarity_score) sorted by score descending
        """
        # Combine job description with resume texts for vectorization
        all_texts = [job_description] + resume_texts
        
        # Fit and transform all texts
        tfidf_matrix = self.vectorizer.fit_transform(all_texts)
        
        # Calculate cosine similarity between job description and each resume
        job_vector = tfidf_matrix[0]  # First vector is job description
        resume_vectors = tfidf_matrix[1:]  # Remaining vectors are resumes
        
        # Compute similarities
        similarities = cosine_similarity(job_vector, resume_vectors)[0]
        
        # Convert to percentages and round to 2 decimal places
        similarity_percentages = [round(similarity * 100, 2) for similarity in similarities]
        
        # Create list of (index, score) pairs and sort by score descending
        ranked_results = [(i, score) for i, score in enumerate(similarity_percentages)]
        ranked_results.sort(key=lambda x: x[1], reverse=True)
        
        return ranked_results
    
    def rank_resumes(self, job_description: str, resume_texts: List[str], filenames: List[str]) -> List[Tuple[str, float]]:
        """Rank resumes based on similarity to job description.
        
        Args:
            job_description: The job description text
            resume_texts: List of preprocessed resume texts
            filenames: List of corresponding resume filenames
            
        Returns:
            List of tuples containing (filename, similarity_percentage) sorted by score descending
        """
        ranked_indices_scores = self.calculate_similarity(job_description, resume_texts)
        
        # Map indices back to filenames
        ranked_results = []
        for idx, score in ranked_indices_scores:
            filename = filenames[idx]
            ranked_results.append((filename, score))
        
        return ranked_results