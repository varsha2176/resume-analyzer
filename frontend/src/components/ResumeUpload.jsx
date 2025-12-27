import { useState, useEffect } from 'react';
import { resumeAPI } from '../services/api';
import { Upload, FileText, Trash2, Award } from 'lucide-react';
import ATSScoreCard from './ATSScoreCard';

function ResumeUpload({ onUploadSuccess }) {
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadResult, setUploadResult] = useState(null);
  const [error, setError] = useState(null);
  const [resumes, setResumes] = useState([]);
  const [selectedResumeForATS, setSelectedResumeForATS] = useState(null);

  useEffect(() => {
    fetchResumes();
  }, []);

  const fetchResumes = async () => {
    try {
      const data = await resumeAPI.getResumes();
      setResumes(data.resumes || []);
    } catch (err) {
      console.error('Failed to fetch resumes:', err);
    }
  };

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
      if (validTypes.includes(file.type)) {
        setSelectedFile(file);
        setError(null);
      } else {
        setError('Please select a PDF, DOCX, or TXT file');
        setSelectedFile(null);
      }
    }
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setError('Please select a file first');
      return;
    }

    try {
      setUploading(true);
      setError(null);
      const result = await resumeAPI.uploadResume(selectedFile);
      setUploadResult(result);
      setSelectedFile(null);
      
      document.getElementById('fileInput').value = '';
      await fetchResumes();
      
      if (onUploadSuccess) {
        onUploadSuccess();
      }
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to upload resume');
      console.error(err);
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this resume?')) {
      try {
        await resumeAPI.deleteResume(id);
        await fetchResumes();
        if (onUploadSuccess) {
          onUploadSuccess();
        }
      } catch (err) {
        setError('Failed to delete resume');
        console.error(err);
      }
    }
  };

  const handleViewATSScore = async (resume) => {
    try {
      const data = await resumeAPI.getATSScore(resume.id);
      setSelectedResumeForATS(data);
    } catch (err) {
      setError('Failed to load ATS score');
      console.error(err);
    }
  };

  const getATSScoreColor = (score) => {
    if (score >= 80) return 'excellent';
    if (score >= 60) return 'good';
    if (score >= 40) return 'fair';
    return 'poor';
  };

  return (
    <div className="resume-upload">
      <h2>Upload Resume</h2>

      <div className="upload-section">
        <div className="file-input-wrapper">
          <input
            id="fileInput"
            type="file"
            accept=".pdf,.docx,.txt"
            onChange={handleFileChange}
            disabled={uploading}
          />
          <label htmlFor="fileInput" className="file-label">
            <Upload size={24} />
            {selectedFile ? selectedFile.name : 'Choose a file (PDF, DOCX, TXT)'}
          </label>
        </div>

        <button
          onClick={handleUpload}
          disabled={!selectedFile || uploading}
          className="upload-button"
        >
          {uploading ? 'Uploading...' : 'Upload & Parse'}
        </button>
      </div>

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      {uploadResult && (
        <div className="success-message">
          <h3>✅ Resume Uploaded Successfully!</h3>
          <div className="parsed-info">
            <p><strong>Name:</strong> {uploadResult.resume.candidate_name}</p>
            <p><strong>Email:</strong> {uploadResult.resume.email || 'Not found'}</p>
            <p><strong>Phone:</strong> {uploadResult.resume.phone || 'Not found'}</p>
            <p><strong>Experience:</strong> {uploadResult.resume.years_of_experience} years</p>
            <p><strong>Education:</strong> {uploadResult.resume.highest_degree}</p>
            <p><strong>Skills:</strong> {uploadResult.resume.skills?.length || 0} found</p>
            
            {uploadResult.resume.ats_scores && (
              <div className="ats-quick-score">
                <Award size={20} />
                <span>ATS Score: </span>
                <span className={`score-badge ${getATSScoreColor(uploadResult.resume.ats_scores.overall_ats_score)}`}>
                  {uploadResult.resume.ats_scores.overall_ats_score}/100
                </span>
              </div>
            )}
          </div>
          
          {uploadResult.resume.ats_scores && (
            <ATSScoreCard 
              atsScores={uploadResult.resume.ats_scores}
              candidateName={uploadResult.resume.candidate_name}
            />
          )}
        </div>
      )}

      <div className="resumes-list">
        <h3>Uploaded Resumes ({resumes.length})</h3>
        {resumes.length === 0 ? (
          <p className="empty-state">No resumes uploaded yet</p>
        ) : (
          <div className="resume-cards">
            {resumes.map((resume) => (
              <div key={resume.id} className="resume-card">
                <div className="resume-header">
                  <FileText size={24} />
                  <h4>{resume.candidate_name}</h4>
                </div>
                <div className="resume-details">
                  <p><strong>Email:</strong> {resume.email || 'N/A'}</p>
                  <p><strong>Phone:</strong> {resume.phone || 'N/A'}</p>
                  <p><strong>Experience:</strong> {resume.years_of_experience} years</p>
                  <p><strong>Education:</strong> {resume.highest_degree}</p>
                  <p><strong>Skills:</strong> {resume.skills?.length || 0}</p>
                  <p><strong>File:</strong> {resume.filename}</p>
                </div>
                <div className="resume-actions">
                  <button
                    onClick={() => handleViewATSScore(resume)}
                    className="ats-button"
                  >
                    <Award size={16} />
                    View ATS Score
                  </button>
                  <button
                    onClick={() => handleDelete(resume.id)}
                    className="delete-button"
                  >
                    <Trash2 size={16} />
                    Delete
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {selectedResumeForATS && (
        <div className="ats-modal-overlay" onClick={() => setSelectedResumeForATS(null)}>
          <div className="ats-modal-content" onClick={(e) => e.stopPropagation()}>
            <button className="modal-close" onClick={() => setSelectedResumeForATS(null)}>×</button>
            <ATSScoreCard 
              atsScores={selectedResumeForATS.ats_scores}
              candidateName={selectedResumeForATS.candidate_name}
            />
          </div>
        </div>
      )}
    </div>
  );
}

export default ResumeUpload;