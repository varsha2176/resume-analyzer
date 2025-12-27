import { useState } from 'react';
import Dashboard from './components/Dashboard';
import ResumeUpload from './components/ResumeUpload';
import JobForm from './components/JobForm';
import MatchResults from './components/MatchResults';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [selectedJob, setSelectedJob] = useState(null);
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const handleRefresh = () => {
    setRefreshTrigger(prev => prev + 1);
  };

  const renderContent = () => {
    switch (activeTab) {
      case 'dashboard':
        return <Dashboard refreshTrigger={refreshTrigger} />;
      case 'upload':
        return <ResumeUpload onUploadSuccess={handleRefresh} />;
      case 'jobs':
        return (
          <JobForm 
            onJobCreated={handleRefresh} 
            onJobSelect={setSelectedJob}
          />
        );
      case 'match':
        return (
          <MatchResults 
            selectedJob={selectedJob} 
            refreshTrigger={refreshTrigger}
          />
        );
      default:
        return <Dashboard refreshTrigger={refreshTrigger} />;
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🎯 AI Resume Analyzer</h1>
        <p>Smart recruitment made simple</p>
      </header>

      <nav className="navigation">
        <button
          className={activeTab === 'dashboard' ? 'active' : ''}
          onClick={() => setActiveTab('dashboard')}
        >
          📊 Dashboard
        </button>
        <button
          className={activeTab === 'upload' ? 'active' : ''}
          onClick={() => setActiveTab('upload')}
        >
          📄 Upload Resume
        </button>
        <button
          className={activeTab === 'jobs' ? 'active' : ''}
          onClick={() => setActiveTab('jobs')}
        >
          💼 Job Postings
        </button>
        <button
          className={activeTab === 'match' ? 'active' : ''}
          onClick={() => setActiveTab('match')}
        >
          🎯 Match Candidates
        </button>
      </nav>

      <main className="main-content">
        {renderContent()}
      </main>

      <footer className="footer">
        <p>© 2024 AI Resume Analyzer | Built with React & Flask</p>
      </footer>
    </div>
  );
}

export default App;