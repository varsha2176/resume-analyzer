import { Award, TrendingUp, AlertCircle, CheckCircle, XCircle } from 'lucide-react';

function ATSScoreCard({ atsScores, candidateName }) {
  if (!atsScores) {
    return <div className="ats-score-card">No ATS scores available</div>;
  }

  const { overall_ats_score, component_scores, suggestions, rating } = atsScores;

  const getScoreClass = (score) => {
    if (score >= 80) return 'excellent';
    if (score >= 60) return 'good';
    if (score >= 40) return 'fair';
    return 'poor';
  };

  const getPriorityIcon = (priority) => {
    if (priority === 'High') return <AlertCircle size={16} />;
    if (priority === 'Medium') return <TrendingUp size={16} />;
    return <CheckCircle size={16} />;
  };

  return (
    <div className="ats-score-card">
      <div className="ats-header">
        <Award size={32} />
        <div>
          <h3>ATS Compatibility Score</h3>
          <p>{candidateName}</p>
        </div>
      </div>

      <div className={`ats-overall-score ${getScoreClass(overall_ats_score)}`}>
        <div className="score-circle">
          <span className="score-value">{overall_ats_score}</span>
          <span className="score-max">/100</span>
        </div>
        <div className="score-label">
          <div className="label-main">{rating}</div>
          <div className="label-sub">ATS Compatibility Rating</div>
        </div>
      </div>

      <div className="ats-breakdown">
        <h4>
          <TrendingUp size={20} />
          Score Breakdown
        </h4>
        
        <div className="breakdown-item">
          <div className="breakdown-header">
            <span>Content Quality</span>
            <span className="breakdown-score">{component_scores.content_quality}/100</span>
          </div>
          <div className="breakdown-bar">
            <div 
              className="breakdown-fill content" 
              style={{ width: `${component_scores.content_quality}%` }}
            />
          </div>
        </div>

        <div className="breakdown-item">
          <div className="breakdown-header">
            <span>Keyword Optimization</span>
            <span className="breakdown-score">{component_scores.keyword_optimization}/100</span>
          </div>
          <div className="breakdown-bar">
            <div 
              className="breakdown-fill keywords" 
              style={{ width: `${component_scores.keyword_optimization}%` }}
            />
          </div>
        </div>

        <div className="breakdown-item">
          <div className="breakdown-header">
            <span>Formatting</span>
            <span className="breakdown-score">{component_scores.formatting}/100</span>
          </div>
          <div className="breakdown-bar">
            <div 
              className="breakdown-fill formatting" 
              style={{ width: `${component_scores.formatting}%` }}
            />
          </div>
        </div>

        <div className="breakdown-item">
          <div className="breakdown-header">
            <span>Completeness</span>
            <span className="breakdown-score">{component_scores.completeness}/100</span>
          </div>
          <div className="breakdown-bar">
            <div 
              className="breakdown-fill completeness" 
              style={{ width: `${component_scores.completeness}%` }}
            />
          </div>
        </div>

        <div className="breakdown-item">
          <div className="breakdown-header">
            <span>Impact & Achievements</span>
            <span className="breakdown-score">{component_scores.impact}/100</span>
          </div>
          <div className="breakdown-bar">
            <div 
              className="breakdown-fill impact" 
              style={{ width: `${component_scores.impact}%` }}
            />
          </div>
        </div>
      </div>

      {suggestions && suggestions.length > 0 && (
        <div className="ats-suggestions">
          <h4>
            <AlertCircle size={20} />
            Improvement Suggestions
          </h4>
          <div className="suggestions-list">
            {suggestions.map((suggestion, index) => (
              <div 
                key={index} 
                className={`suggestion-item priority-${suggestion.priority.toLowerCase()}`}
              >
                <div className="suggestion-header">
                  {getPriorityIcon(suggestion.priority)}
                  <span className={`priority-badge ${suggestion.priority.toLowerCase()}`}>
                    {suggestion.priority}
                  </span>
                  <span className="category-badge">{suggestion.category}</span>
                  <span className="impact-badge">{suggestion.impact}</span>
                </div>
                <p className="suggestion-text">{suggestion.suggestion}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="ats-footer">
        <AlertCircle size={18} />
        <span>
          ATS Score is calculated based on content quality, keyword optimization, 
          formatting, completeness, and impact of your resume.
        </span>
      </div>
    </div>
  );
}

export default ATSScoreCard;