import { useState, useEffect } from 'react';
import { jobAPI } from '../services/api';
import { Briefcase, Trash2, Plus } from 'lucide-react';

function JobForm({ onJobCreated, onJobSelect }) {
  const [formData, setFormData] = useState({
    title: '',
    company: '',
    location: '',
    description: '',
    explicit_skills: ''
  });
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(false);
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    try {
      const data = await jobAPI.getJobs();
      setJobs(data.jobs || []);
    } catch (err) {
      console.error('Failed to fetch jobs:', err);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!formData.title || !formData.description) {
      setError('Title and description are required');
      return;
    }

    try {
      setSubmitting(true);
      setError(null);
      await jobAPI.createJob(formData);
      
      setSuccess(true);
      setFormData({
        title: '',
        company: '',
        location: '',
        description: '',
        explicit_skills: ''
      });
      
      await fetchJobs();
      
      if (onJobCreated) {
        onJobCreated();
      }

      setTimeout(() => setSuccess(false), 3000);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to create job');
      console.error(err);
    } finally {
      setSubmitting(false);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this job?')) {
      try {
        await jobAPI.deleteJob(id);
        await fetchJobs();
        if (onJobCreated) {
          onJobCreated();
        }
      } catch (err) {
        setError('Failed to delete job');
        console.error(err);
      }
    }
  };

  const handleSelectJob = (job) => {
    if (onJobSelect) {
      onJobSelect(job);
    }
  };

  return (
    <div className="job-form-container">
      <h2>Create Job Description</h2>

      <form onSubmit={handleSubmit} className="job-form">
        <div className="form-group">
          <label htmlFor="title">Job Title *</label>
          <input
            type="text"
            id="title"
            name="title"
            value={formData.title}
            onChange={handleChange}
            placeholder="e.g., Senior Software Engineer"
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="company">Company</label>
          <input
            type="text"
            id="company"
            name="company"
            value={formData.company}
            onChange={handleChange}
            placeholder="e.g., Tech Corp"
          />
        </div>

        <div className="form-group">
          <label htmlFor="location">Location</label>
          <input
            type="text"
            id="location"
            name="location"
            value={formData.location}
            onChange={handleChange}
            placeholder="e.g., Remote / New York, NY"
          />
        </div>

        <div className="form-group highlight-field">
          <label htmlFor="explicit_skills">
            <Plus size={18} />
            Required Skills (One per line or comma-separated) *
            <span className="field-badge">NEW - Improves Matching!</span>
          </label>
          <textarea
            id="explicit_skills"
            name="explicit_skills"
            value={formData.explicit_skills}
            onChange={handleChange}
            placeholder="Example:
Python
Machine Learning
React
SQL
AWS
Docker"
            rows="6"
          />
          <p className="field-hint">
            💡 Tip: Explicitly listing skills dramatically improves matching accuracy!
          </p>
        </div>

        <div className="form-group">
          <label htmlFor="description">Full Job Description *</label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            placeholder="Paste the full job description here. Include responsibilities, requirements, and qualifications."
            rows="10"
            required
          />
        </div>

        {error && <div className="error-message">{error}</div>}
        {success && <div className="success-message">Job created successfully!</div>}

        <button
          type="submit"
          disabled={submitting}
          className="submit-button"
        >
          {submitting ? 'Creating...' : 'Create Job'}
        </button>
      </form>

      <div className="jobs-list">
        <h3>Posted Jobs ({jobs.length})</h3>
        {jobs.length === 0 ? (
          <p className="empty-state">No jobs posted yet</p>
        ) : (
          <div className="job-cards">
            {jobs.map((job) => (
              <div key={job.id} className="job-card">
                <div className="job-header">
                  <Briefcase size={24} />
                  <div>
                    <h4>{job.title}</h4>
                    {job.company && <p className="company">{job.company}</p>}
                    {job.location && <p className="location">📍 {job.location}</p>}
                  </div>
                </div>
                <div className="job-details">
                  <p><strong>Required Skills:</strong> {job.required_skills?.join(', ') || 'N/A'}</p>
                  <p><strong>Experience:</strong> {job.required_experience || 0} years</p>
                  <p><strong>Education:</strong> {job.required_education || 'N/A'}</p>
                </div>
                <div className="job-actions">
                  <button
                    onClick={() => handleSelectJob(job)}
                    className="select-button"
                  >
                    View Candidates
                  </button>
                  <button
                    onClick={() => handleDelete(job.id)}
                    className="delete-button"
                  >
                    <Trash2 size={16} />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default JobForm;