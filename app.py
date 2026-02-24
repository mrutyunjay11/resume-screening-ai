"""Flask application for AI-Powered Resume Ranker."""

from flask import Flask, request, render_template, redirect, url_for, send_file
import os
from werkzeug.utils import secure_filename
import csv
from io import StringIO, BytesIO
from config import Config
from preprocessing import TextPreprocessor
from ranking import ResumeRanker


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize modules
    text_preprocessor = TextPreprocessor()
    resume_ranker = ResumeRanker()
    
    # Ensure upload folder exists
    Config.init_app()
    
    def allowed_file(filename):
        """Check if uploaded file has allowed extension."""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS
    
    @app.route('/')
    def index():
        """Render the main page."""
        return render_template('index.html')
    
    @app.route('/upload', methods=['POST'])
    def upload_resumes():
        """Handle resume uploads and ranking."""
        if 'resumes' not in request.files:
            return redirect(request.url)
        
        files = request.files.getlist('resumes')
        job_description = request.form['job_description']
        
        if not job_description.strip():
            return render_template('index.html', error="Job description is required.")
        
        # Process uploaded files
        resume_paths = []
        filenames = []
        
        for file in files:
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                resume_paths.append(filepath)
                filenames.append(filename)
        
        if not resume_paths:
            return render_template('index.html', error="No valid PDF files uploaded.")
        
        # Process resumes and extract text
        resume_texts = []
        for path in resume_paths:
            processed_text = text_preprocessor.process_resume(path)
            resume_texts.append(processed_text)
        
        # Process job description
        processed_job_desc = text_preprocessor.preprocess_text(job_description)
        
        # Rank resumes
        ranked_results = resume_ranker.rank_resumes(processed_job_desc, resume_texts, filenames)
        
        return render_template('results.html', results=ranked_results)
    
    @app.route('/export_csv')
    def export_csv():
        """Export ranking results as CSV."""
        # Get results from query parameters (in a real app, this would come from a database/session)
        results_str = request.args.get('results', '')
        if not results_str:
            return redirect(url_for('index'))
        
        # Parse results from string format (filename|score,filename|score,...)
        results = []
        pairs = results_str.split(',')
        for pair in pairs:
            if '|' in pair:
                filename, score = pair.split('|', 1)
                results.append((filename, float(score)))
        
        # Create CSV in memory
        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(['Filename', 'Score %'])
        for filename, score in results:
            writer.writerow([filename, score])
        
        # Convert to bytes for binary mode
        csv_content = output.getvalue().encode('utf-8')
        
        # Send CSV as download
        output.seek(0)
        return send_file(
            BytesIO(csv_content),
            mimetype='text/csv',
            as_attachment=True,
            download_name='resume_rankings.csv'
        )
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='127.0.0.1', port=5001)