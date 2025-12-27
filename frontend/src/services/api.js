import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

export const resumeAPI = {
  uploadResume: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await axios.post(`${API_BASE_URL}/upload-resume`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
    return response.data;
  },
  
  getResumes: async () => {
    const response = await api.get('/resumes');
    return response.data;
  },
  
  getResume: async (id) => {
    const response = await api.get(`/resumes/${id}`);
    return response.data;
  },
  
  getATSScore: async (id) => {
    const response = await api.get(`/resumes/${id}/ats-score`);
    return response.data;
  },
  
  deleteResume: async (id) => {
    const response = await api.delete(`/resumes/${id}`);
    return response.data;
  }
};

export const jobAPI = {
  createJob: async (jobData) => {
    const response = await api.post('/create-job', jobData);
    return response.data;
  },
  
  getJobs: async () => {
    const response = await api.get('/jobs');
    return response.data;
  },
  
  getJob: async (id) => {
    const response = await api.get(`/jobs/${id}`);
    return response.data;
  },
  
  deleteJob: async (id) => {
    const response = await api.delete(`/jobs/${id}`);
    return response.data;
  },
  
  matchResumeToJob: async (resumeId, jobId) => {
    const response = await api.get(`/match/${resumeId}/${jobId}`);
    return response.data;
  },
  
  getRankedCandidates: async (jobId) => {
    const response = await api.get(`/candidates/${jobId}`);
    return response.data;
  },
  
  getDashboardStats: async () => {
    const response = await api.get('/dashboard/stats');
    return response.data;
  }
};

export default api;