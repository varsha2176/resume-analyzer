import { useState, useEffect } from 'react';
import { jobAPI } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

function Dashboard({ refreshTrigger }) {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchStats();
  }, [refreshTrigger]);

  const fetchStats = async () => {
    try {
      setLoading(true);
      const data = await jobAPI.getDashboardStats();
      setStats(data);
      setError(null);
    } catch (err) {
      setError('Failed to load dashboard statistics');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (!stats) {
    return <div className="error">No data available</div>;
  }

  const summaryData = [
    { name: 'Resumes', value: stats.total_resumes },
    { name: 'Jobs', value: stats.total_jobs },
    { name: 'Matches', value: stats.total_matches }
  ];

  return (
    <div className="dashboard">
      <h2>Dashboard Overview</h2>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>{stats.total_resumes}</h3>
          <p>Total Resumes</p>
        </div>
        <div className="stat-card">
          <h3>{stats.total_jobs}</h3>
          <p>Active Jobs</p>
        </div>
        <div className="stat-card">
          <h3>{stats.total_matches}</h3>
          <p>Total Matches</p>
        </div>
        <div className="stat-card">
          <h3>{stats.average_match_score}%</h3>
          <p>Avg Match Score</p>
        </div>
      </div>

      <div className="charts-container">
        <div className="chart-box">
          <h3>System Overview</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={summaryData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="value" fill="#8884d8" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-box">
          <h3>Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={summaryData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {summaryData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      {stats.recent_matches && stats.recent_matches.length > 0 && (
        <div className="recent-matches">
          <h3>Recent Matches</h3>
          <table>
            <thead>
              <tr>
                <th>Resume ID</th>
                <th>Job ID</th>
                <th>Overall Score</th>
                <th>Skill Score</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {stats.recent_matches.map((match) => (
                <tr key={match.id}>
                  <td>{match.resume_id}</td>
                  <td>{match.job_id}</td>
                  <td>
                    <span className={`score ${match.overall_score >= 70 ? 'high' : match.overall_score >= 50 ? 'medium' : 'low'}`}>
                      {match.overall_score}%
                    </span>
                  </td>
                  <td>{match.skill_score}%</td>
                  <td>{new Date(match.created_at).toLocaleDateString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default Dashboard;