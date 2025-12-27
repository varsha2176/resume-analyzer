import { CheckCircle, XCircle, AlertCircle } from 'lucide-react';

function SkillGapAnalysis({ candidate }) {
  if (!candidate) return null;

  const { matched_skills, missing_skills, skill_gap } = candidate;

  return (
    <div className="skill-gap-analysis">
      <h3>Detailed Analysis for {candidate.candidate_name}</h3>

      <div className="skill-gap-summary">
        <div className="gap-stat">
          <div className="stat-value">{skill_gap?.matched_percentage || 0}%</div>
          <div className="stat-label">Skills Matched</div>
        </div>
        <div className="gap-stat">
          <div className="stat-value">{skill_gap?.gap_percentage || 0}%</div>
          <div className="stat-label">Skills Gap</div>
        </div>
        <div className="gap-stat">
          <div className="stat-value">{skill_gap?.total_required || 0}</div>
          <div className="stat-label">Total Required</div>
        </div>
      </div>

      <div className="skills-comparison">
        <div className="matched-skills">
          <h4>
            <CheckCircle size={20} color="#10b981" />
            Matched Skills ({matched_skills?.length || 0})
          </h4>
          {matched_skills && matched_skills.length > 0 ? (
            <ul>
              {matched_skills.map((skill, index) => (
                <li key={index} className="skill-item matched">
                  <CheckCircle size={16} />
                  {skill}
                </li>
              ))}
            </ul>
          ) : (
            <p className="empty">No matched skills</p>
          )}
        </div>

        <div className="missing-skills">
          <h4>
            <XCircle size={20} color="#ef4444" />
            Missing Skills ({missing_skills?.length || 0})
          </h4>
          {missing_skills && missing_skills.length > 0 ? (
            <ul>
              {missing_skills.map((skill, index) => (
                <li key={index} className="skill-item missing">
                  <XCircle size={16} />
                  {skill}
                </li>
              ))}
            </ul>
          ) : (
            <p className="empty">All required skills present!</p>
          )}
        </div>
      </div>

      {missing_skills && missing_skills.length > 0 && (
        <div className="recommendations">
          <h4>
            <AlertCircle size={20} color="#f59e0b" />
            Recommendations
          </h4>
          <p>The candidate could benefit from training in the following areas:</p>
          <ul>
            {missing_skills.slice(0, 5).map((skill, index) => (
              <li key={index}>{skill}</li>
            ))}
          </ul>
        </div>
      )}

      <div className="score-details">
        <h4>Score Breakdown</h4>
        <div className="score-bars">
          <div className="score-bar-item">
            <label>Overall Match</label>
            <div className="bar-container">
              <div
                className="bar-fill overall"
                style={{ width: `${candidate.overall_score}%` }}
              >
                {candidate.overall_score}%
              </div>
            </div>
          </div>
          <div className="score-bar-item">
            <label>Skills</label>
            <div className="bar-container">
              <div
                className="bar-fill skills"
                style={{ width: `${candidate.skill_score}%` }}
              >
                {candidate.skill_score}%
              </div>
            </div>
          </div>
          <div className="score-bar-item">
            <label>Experience</label>
            <div className="bar-container">
              <div
                className="bar-fill experience"
                style={{ width: `${candidate.experience_score}%` }}
              >
                {candidate.experience_score}%
              </div>
            </div>
          </div>
          <div className="score-bar-item">
            <label>Education</label>
            <div className="bar-container">
              <div
                className="bar-fill education"
                style={{ width: `${candidate.education_score}%` }}
              >
                {candidate.education_score}%
              </div>
            </div>
          </div>
          <div className="score-bar-item">
            <label>Keywords</label>
            <div className="bar-container">
              <div
                className="bar-fill keywords"
                style={{ width: `${candidate.keyword_score}%` }}
              >
                {candidate.keyword_score}%
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default SkillGapAnalysis;