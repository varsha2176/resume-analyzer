import { useState, useEffect } from 'react';
import { jobAPI } from '../services/api';
import SkillGapAnalysis from './SkillGapAnalysis';
import { User, Mail, Phone } from 'lucide-react';

function MatchResults({ selectedJob, refreshTrigger }) {
  const [jobs, setJobs] = useState([]);
  const [selectedJobId, setSelectedJobId] = useState(null);
  const [candidates, setCandidates] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [selectedCandidate, setSelectedCandidate] = useState(null);

  useEffect(() => {
    fetchJobs();
  }, [refreshTrigger]);

  useEffect(() => {
    if (selectedJob) {
      setSelectedJobId(selectedJob.id);
      fetchCandidates(selectedJob.id);
    }
  }, [selectedJob]);

  const fetchJobs = async () => {
    try {
      const data = await jobAPI.getJobs();
      setJobs(data.jobs || []);
    } catch (err) {
      console.error('Failed to fetch jobs:', err);
    }
  };

  const fetchCandidates = async (jobId) => {
    if (!jobId) return;

    try {
      setLoading(true);
      setError(null);
      const data = await jobAPI.getRankedCandidates(jobId);
      setCandidates(data.candidates || []);
    } catch (err) {
      setError('Failed to load candidates');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleJobSelect = (e) => {
    const jobId = parseInt(e.target.value);
    setSelectedJobId(jobId);
    if (jobId) {
      fetchCandidates(jobId);
    } else {
      setCandidates([]);
    }
    setSelectedCandidate(null);
  };

  const getScoreColor = (score) => {
    if (score >= 70) return 'high';
    if (score >= 50) return 'medium';
    return 'low';
  };

  const getScoreLabel = (score) => {
    if (score >= 80) return 'Excellent Match';
    if (score >= 70) return 'Good Match';
    if (score >= 60) return 'Fair Match';
    if (score >= 50) return 'Moderate Match';
    return 'Low Match';
  };

  return (
    <div className="match-results">
      <h2>Candidate Matching</h2>

      <div className="job-selector">
        <label htmlFor="jobSelect">Select Job:</label>
        <select
          id="jobSelect"
          value={selectedJobId || ''}
          onChange={handleJobSelect}
        >
          <option value="">-- Select a job --</option>
          {jobs.map((job) => (
            <option key={job.id} value={job.id}>
              {job.title} {job.company && `- ${job.company}`}
            </option>
          ))}
        </select>
      </div>

      {loading && <div className="loading">Loading candidates...</div>}
      {error && <div className="error-message">{error}</div>}

      {!loading && candidates.length === 0 && selectedJobId && (
        <div className="empty-state">
          No candidates found. Upload some resumes first!
        </div>
      )}

      {candidates.length > 0 && (
        <div className="candidates-section">
          <h3>Top Candidates ({candidates.length})</h3>
          
          <div className="candidates-grid">
            {candidates.map((candidate, index) => (
              <div
                key={candidate.resume_id}
                className={`candidate-card ${selectedCandidate?.resume_id === candidate.resume_id ? 'selected' : ''}`}
                onClick={() => setSelectedCandidate(candidate)}
              >
                <div className="candidate-rank">#{index + 1}</div>
                
                <div className="candidate-header">
                  <User size={32} />
                  <div>
                    <h4>{candidate.candidate_name}</h4>
                    <p className="experience">
                      {candidate.years_of_experience} years experience
                    </p>
                  </div>
                </div>

                <div className="score-section">
                  <div className={`overall-score ${getScoreColor(candidate.overall_score)}`}>
                    {candidate.overall_score}%
                  </div>
                  <p className="score-label">{getScoreLabel(candidate.overall_score)}</p>
                </div>

                <div className="scores-breakdown">
                  <div className="score-item">
                    <span>Skills</span>
                    <span className={getScoreColor(candidate.skill_score)}>
                      {candidate.skill_score}%
                    </span>
                  </div>
                  <div className="score-item">
                    <span>Experience</span>
                    <span className={getScoreColor(candidate.experience_score)}>
                      {candidate.experience_score}%
                    </span>
                  </div>
                  <div className="score-item">
                    <span>Education</span>
                    <span className={getScoreColor(candidate.education_score)}>
                      {candidate.education_score}%
                    </span>
                  </div>
                </div>

                <div className="candidate-contact">
                  {candidate.email && (
                    <p><Mail size={14} /> {candidate.email}</p>
                  )}
                  {candidate.phone && (
                    <p><Phone size={14} /> {candidate.phone}</p>
                  )}
                </div>
              </div>
            ))}
          </div>

          {selectedCandidate && (
            <SkillGapAnalysis candidate={selectedCandidate} />
          )}
        </div>
      )}
    </div>
  );
}

export default MatchResults;