# 🎯 AI Resume Analyzer + Job Matcher

An intelligent HR-Tech system that automates resume screening and matches candidates to job openings using Natural Language Processing (NLP).

## 🌟 Features

- **Resume Parsing**: Automatically extract structured information from PDF, DOCX, and TXT files
- **Job Description Analysis**: Parse job requirements, skills, and qualifications
- **Intelligent Matching**: AI-powered matching algorithm with weighted scoring
- **Skill Gap Analysis**: Identify missing skills and provide recommendations
- **Interactive Dashboard**: Beautiful visualizations and analytics
- **Candidate Ranking**: Automatically rank candidates by match score
- **Real-time Processing**: Fast parsing and matching

## 🏗️ Architecture

### Backend (Python/Flask)
- **Framework**: Flask with Flask-CORS
- **NLP**: Spacy, NLTK, Sentence Transformers
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Parsing**: PDFMiner, python-docx
- **Matching**: Scikit-learn (TF-IDF, Cosine Similarity)

### Frontend (React)
- **Framework**: React 18 with Vite
- **Charts**: Recharts
- **Icons**: Lucide React
- **HTTP Client**: Axios
- **Styling**: Custom CSS

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- Git

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/your-username/resume-analyzer.git
cd resume-analyzer
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLP models
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('stopwords'); nltk.download('punkt')"

# Set up environment variables
cp .env.example .env
# Edit .env with your database credentials

# Initialize database
createdb resume_db
psql resume_db < ../database/init_db.sql

# Run backend server
python run.py
```

Backend will run on `http://localhost:5000`

### 3. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will run on `http://localhost:5173`

## 📁 Project Structure

```
resume-analyzer/
├── backend/
│   ├── app/
│   │   ├── parsers/          # Resume & job parsers
│   │   ├── matching/         # Matching algorithm
│   │   ├── routes/           # API endpoints
│   │   ├── models.py         # Database models
│   │   └── config.py         # Configuration
│   ├── uploads/              # Uploaded resumes
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── services/         # API services
│   │   └── App.jsx
│   └── package.json
├── database/
│   └── init_db.sql          # Database schema
└── tests/
    ├── test_parser.py
    └── test_matcher.py
```

## 🔌 API Endpoints

### Resumes
- `POST /api/upload-resume` - Upload and parse resume
- `GET /api/resumes` - Get all resumes
- `GET /api/resumes/<id>` - Get specific resume
- `DELETE /api/resumes/<id>` - Delete resume

### Jobs
- `POST /api/create-job` - Create job description
- `GET /api/jobs` - Get all jobs
- `GET /api/jobs/<id>` - Get specific job
- `DELETE /api/jobs/<id>` - Delete job

### Matching
- `GET /api/match/<resume_id>/<job_id>` - Match resume to job
- `GET /api/candidates/<job_id>` - Get ranked candidates for job
- `GET /api/dashboard/stats` - Get dashboard statistics

## 🎨 Key Components

### Resume Parser
Extracts:
- Candidate name, email, phone
- Skills (technical and soft skills)
- Work experience
- Education details
- Certifications
- Years of experience

### Job Parser
Extracts:
- Required and preferred skills
- Experience requirements
- Education requirements
- Job responsibilities

### Matching Algorithm
Calculates scores based on:
- **Skills (40%)**: Required and preferred skill matching
- **Experience (30%)**: Years of experience comparison
- **Education (20%)**: Degree level matching
- **Keywords (10%)**: TF-IDF cosine similarity

## 🧪 Testing

```bash
# Run backend tests
cd backend
python -m pytest tests/

# Or use unittest
python -m unittest discover tests
```

## 🔧 Configuration

Edit `backend/app/config.py` to adjust:
- Matching weights (skill, experience, education, keyword)
- Minimum match score threshold
- Top candidates to return
- File upload limits

## 📊 Matching Scores

- **80-100%**: Excellent Match - Highly recommended
- **70-79%**: Good Match - Recommended
- **60-69%**: Fair Match - Consider with reservations
- **50-59%**: Moderate Match - May need training
- **Below 50%**: Low Match - Not recommended

## 🔒 Security Considerations

- Input validation on file uploads
- SQL injection prevention with ORM
- File type restrictions
- File size limits
- CORS configuration
- Environment variables for sensitive data

## 🚀 Deployment

### Backend (Heroku/Railway)
```bash
# Add Procfile
web: gunicorn run:app

# Deploy
git push heroku main
```

### Frontend (Netlify/Vercel)
```bash
npm run build
# Deploy dist folder
```

## 📈 Future Enhancements

- [ ] LinkedIn API integration
- [ ] Course recommendations based on skill gaps
- [ ] AI chatbot for candidate queries
- [ ] Email notifications
- [ ] Advanced analytics and reporting
- [ ] Multi-language support
- [ ] Video interview scheduling
- [ ] ATS integration

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Spacy for NLP capabilities
- Flask for backend framework
- React for frontend framework
- Anthropic Claude for development assistance

## 📧 Contact

For questions or support, please contact: your.email@example.com

---

**Built with ❤️ using React, Flask, and AI**