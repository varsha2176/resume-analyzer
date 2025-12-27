# 📘 API Documentation

Complete API reference for the AI Resume Analyzer backend.

## Base URL

```
Development: http://localhost:5000/api
Production: https://your-api-domain.com/api
```

## Authentication

Currently, the API does not require authentication. For production, consider implementing JWT tokens or API keys.

## Response Format

All responses follow this structure:

```json
{
  "data": {},      // Response data
  "error": null    // Error message (if any)
}
```

## Error Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error

---

## 📄 Resume Endpoints

### Upload Resume

Upload and parse a resume file.

**Endpoint**: `POST /upload-resume`

**Content-Type**: `multipart/form-data`

**Request Body**:
```
file: File (PDF, DOCX, or TXT)
```

**Response**: `201 Created`
```json
{
  "message": "Resume uploaded and parsed successfully",
  "resume": {
    "id": 1,
    "filename": "john_doe_resume.pdf",
    "candidate_name": "John Doe",
    "email": "john.doe@email.com",
    "phone": "+1-555-123-4567",
    "skills": [
      {
        "skill": "python",
        "category": "programming"
      },
      {
        "skill": "react",
        "category": "web"
      }
    ],
    "experience": [
      {
        "company": "Tech Corp",
        "position": "Software Engineer"
      }
    ],
    "education": [
      {
        "degree": "Bachelor",
        "context": "Bachelor of Science in Computer Science"
      }
    ],
    "certifications": [
      "AWS Certified Developer"
    ],
    "years_of_experience": 5.0,
    "highest_degree": "Bachelors",
    "created_at": "2024-01-15T10:30:00"
  }
}
```

**Example**:
```bash
curl -X POST http://localhost:5000/api/upload-resume \
  -F "file=@resume.pdf"
```

---

### Get All Resumes

Retrieve all uploaded resumes.

**Endpoint**: `GET /resumes`

**Response**: `200 OK`
```json
{
  "count": 2,
  "resumes": [
    {
      "id": 1,
      "candidate_name": "John Doe",
      "email": "john.doe@email.com",
      "phone": "+1-555-123-4567",
      "skills": [...],
      "years_of_experience": 5.0,
      "highest_degree": "Bachelors",
      "created_at": "2024-01-15T10:30:00"
    },
    {
      "id": 2,
      "candidate_name": "Jane Smith",
      "email": "jane.smith@email.com",
      "phone": "+1-555-987-6543",
      "skills": [...],
      "years_of_experience": 3.0,
      "highest_degree": "Masters",
      "created_at": "2024-01-15T11:45:00"
    }
  ]
}
```

**Example**:
```bash
curl http://localhost:5000/api/resumes
```

---

### Get Single Resume

Retrieve a specific resume by ID.

**Endpoint**: `GET /resumes/:id`

**Parameters**:
- `id` (integer) - Resume ID

**Response**: `200 OK`
```json
{
  "id": 1,
  "filename": "john_doe_resume.pdf",
  "candidate_name": "John Doe",
  "email": "john.doe@email.com",
  "phone": "+1-555-123-4567",
  "skills": [...],
  "experience": [...],
  "education": [...],
  "certifications": [...],
  "years_of_experience": 5.0,
  "highest_degree": "Bachelors",
  "created_at": "2024-01-15T10:30:00"
}
```

**Example**:
```bash
curl http://localhost:5000/api/resumes/1
```

---

### Delete Resume

Delete a resume and its associated file.

**Endpoint**: `DELETE /resumes/:id`

**Parameters**:
- `id` (integer) - Resume ID

**Response**: `200 OK`
```json
{
  "message": "Resume deleted successfully"
}
```

**Example**:
```bash
curl -X DELETE http://localhost:5000/api/resumes/1
```

---

## 💼 Job Endpoints

### Create Job Description

Create a new job posting.

**Endpoint**: `POST /create-job`

**Content-Type**: `application/json`

**Request Body**:
```json
{
  "title": "Senior Software Engineer",
  "company": "Tech Corp",
  "location": "Remote",
  "description": "We are looking for an experienced software engineer with 5+ years of experience in Python, JavaScript, and React. The ideal candidate should have a Bachelor's degree in Computer Science and strong problem-solving skills. Responsibilities include developing scalable web applications, mentoring junior developers, and collaborating with cross-functional teams."
}
```

**Response**: `201 Created`
```json
{
  "message": "Job description created successfully",
  "job": {
    "id": 1,
    "title": "Senior Software Engineer",
    "company": "Tech Corp",
    "location": "Remote",
    "required_skills": [
      "python",
      "javascript",
      "react"
    ],
    "preferred_skills": [
      "docker",
      "kubernetes"
    ],
    "required_experience": 5.0,
    "required_education": "Bachelors",
    "description": "We are looking for...",
    "responsibilities": [
      "Developing scalable web applications",
      "Mentoring junior developers",
      "Collaborating with cross-functional teams"
    ],
    "created_at": "2024-01-15T12:00:00"
  }
}
```

**Example**:
```bash
curl -X POST http://localhost:5000/api/create-job \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Senior Software Engineer",
    "company": "Tech Corp",
    "location": "Remote",
    "description": "We are looking for..."
  }'
```

---

### Get All Jobs

Retrieve all job descriptions.

**Endpoint**: `GET /jobs`

**Response**: `200 OK`
```json
{
  "count": 2,
  "jobs": [
    {
      "id": 1,
      "title": "Senior Software Engineer",
      "company": "Tech Corp",
      "location": "Remote",
      "required_skills": [...],
      "required_experience": 5.0,
      "required_education": "Bachelors",
      "created_at": "2024-01-15T12:00:00"
    },
    {
      "id": 2,
      "title": "Data Scientist",
      "company": "AI Startup",
      "location": "New York, NY",
      "required_skills": [...],
      "required_experience": 3.0,
      "required_education": "Masters",
      "created_at": "2024-01-15T13:30:00"
    }
  ]
}
```

**Example**:
```bash
curl http://localhost:5000/api/jobs
```

---

### Get Single Job

Retrieve a specific job by ID.

**Endpoint**: `GET /jobs/:id`

**Parameters**:
- `id` (integer) - Job ID

**Response**: `200 OK`
```json
{
  "id": 1,
  "title": "Senior Software Engineer",
  "company": "Tech Corp",
  "location": "Remote",
  "required_skills": ["python", "javascript", "react"],
  "preferred_skills": ["docker", "kubernetes"],
  "required_experience": 5.0,
  "required_education": "Bachelors",
  "description": "Full job description...",
  "responsibilities": [...],
  "created_at": "2024-01-15T12:00:00"
}
```

**Example**:
```bash
curl http://localhost:5000/api/jobs/1
```

---

### Delete Job

Delete a job description.

**Endpoint**: `DELETE /jobs/:id`

**Parameters**:
- `id` (integer) - Job ID

**Response**: `200 OK`
```json
{
  "message": "Job deleted successfully"
}
```

**Example**:
```bash
curl -X DELETE http://localhost:5000/api/jobs/1
```

---

## 🎯 Matching Endpoints

### Match Resume to Job

Calculate match score between a specific resume and job.

**Endpoint**: `GET /match/:resume_id/:job_id`

**Parameters**:
- `resume_id` (integer) - Resume ID
- `job_id` (integer) - Job ID

**Response**: `200 OK`
```json
{
  "id": 1,
  "resume_id": 1,
  "job_id": 1,
  "candidate_name": "John Doe",
  "job_title": "Senior Software Engineer",
  "overall_score": 78.5,
  "skill_score": 85.0,
  "experience_score": 100.0,
  "education_score": 100.0,
  "keyword_score": 65.0,
  "matched_skills": [
    "python",
    "javascript",
    "react"
  ],
  "missing_skills": [
    "docker",
    "kubernetes"
  ],
  "skill_gap": {
    "matched_percentage": 75.0,
    "gap_percentage": 25.0,
    "total_required": 4,
    "matched_count": 3,
    "missing_count": 1
  },
  "created_at": "2024-01-15T14:00:00"
}
```

**Example**:
```bash
curl http://localhost:5000/api/match/1/1
```

---

### Get Ranked Candidates

Get all candidates ranked by match score for a specific job.

**Endpoint**: `GET /candidates/:job_id`

**Parameters**:
- `job_id` (integer) - Job ID

**Response**: `200 OK`
```json
{
  "job_id": 1,
  "job_title": "Senior Software Engineer",
  "total_candidates": 3,
  "candidates": [
    {
      "resume_id": 1,
      "candidate_name": "John Doe",
      "email": "john.doe@email.com",
      "phone": "+1-555-123-4567",
      "years_of_experience": 5.0,
      "overall_score": 85.0,
      "skill_score": 90.0,
      "experience_score": 100.0,
      "education_score": 100.0,
      "keyword_score": 70.0,
      "matched_skills": ["python", "javascript", "react"],
      "missing_skills": ["docker"],
      "skill_gap": {
        "matched_percentage": 85.0,
        "gap_percentage": 15.0
      }
    },
    {
      "resume_id": 2,
      "candidate_name": "Jane Smith",
      "email": "jane.smith@email.com",
      "phone": "+1-555-987-6543",
      "years_of_experience": 3.0,
      "overall_score": 72.0,
      "skill_score": 75.0,
      "experience_score": 80.0,
      "education_score": 100.0,
      "keyword_score": 60.0,
      "matched_skills": ["python", "javascript"],
      "missing_skills": ["react", "docker"],
      "skill_gap": {
        "matched_percentage": 60.0,
        "gap_percentage": 40.0
      }
    }
  ]
}
```

**Example**:
```bash
curl http://localhost:5000/api/candidates/1
```

---

## 📊 Dashboard Endpoints

### Get Dashboard Statistics

Retrieve overall system statistics.

**Endpoint**: `GET /dashboard/stats`

**Response**: `200 OK`
```json
{
  "total_resumes": 15,
  "total_jobs": 8,
  "total_matches": 120,
  "average_match_score": 68.5,
  "recent_matches": [
    {
      "id": 120,
      "resume_id": 15,
      "job_id": 8,
      "overall_score": 82.0,
      "created_at": "2024-01-15T15:30:00"
    },
    {
      "id": 119,
      "resume_id": 14,
      "job_id": 7,
      "overall_score": 75.5,
      "created_at": "2024-01-15T14:45:00"
    }
  ]
}
```

**Example**:
```bash
curl http://localhost:5000/api/dashboard/stats
```

---

## 📝 Request Examples

### JavaScript (Axios)

```javascript
import axios from 'axios';

// Upload Resume
const uploadResume = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(
    'http://localhost:5000/api/upload-resume',
    formData,
    {
      headers: { 'Content-Type': 'multipart/form-data' }
    }
  );
  return response.data;
};

// Create Job
const createJob = async (jobData) => {
  const response = await axios.post(
    'http://localhost:5000/api/create-job',
    jobData
  );
  return response.data;
};

// Get Ranked Candidates
const getCandidates = async (jobId) => {
  const response = await axios.get(
    `http://localhost:5000/api/candidates/${jobId}`
  );
  return response.data;
};
```

### Python (Requests)

```python
import requests

# Upload Resume
def upload_resume(file_path):
    with open(file_path, 'rb') as file:
        files = {'file': file}
        response = requests.post(
            'http://localhost:5000/api/upload-resume',
            files=files
        )
    return response.json()

# Create Job
def create_job(job_data):
    response = requests.post(
        'http://localhost:5000/api/create-job',
        json=job_data
    )
    return response.json()

# Get Ranked Candidates
def get_candidates(job_id):
    response = requests.get(
        f'http://localhost:5000/api/candidates/{job_id}'
    )
    return response.json()
```

---

## 🔍 Rate Limiting

Currently, no rate limiting is implemented. For production, consider:

- 100 requests per hour per IP for upload endpoints
- 1000 requests per hour per IP for read endpoints

---

## 🐛 Error Responses

### 400 Bad Request
```json
{
  "error": "Title and description are required"
}
```

### 404 Not Found
```json
{
  "error": "Resume not found"
}
```

### 500 Internal Server Error
```json
{
  "error": "An unexpected error occurred"
}
```

---

## 📚 Additional Resources

- [GitHub Repository](https://github.com/your-username/resume-analyzer)
- [Deployment Guide](./DEPLOYMENT_GUIDE.md)
- [Frontend Documentation](../frontend/README.md)

---

**API Version**: 1.0.0  
**Last Updated**: January 2024