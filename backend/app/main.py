from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.models import init_db

def create_app():
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": Config.CORS_ORIGINS,
            "methods": ["GET", "POST", "PUT", "DELETE"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # Initialize configuration
    Config.init_app(app)
    
    # Initialize database
    init_db()
    
    # Register blueprints
    from app.routes import resume_routes, job_routes
    app.register_blueprint(resume_routes.bp)
    app.register_blueprint(job_routes.bp)
    
    # Root endpoint
    @app.route('/')
    def index():
        return {
            'message': 'AI Resume Analyzer API',
            'version': '1.0.0',
            'endpoints': {
                'resumes': '/api/resumes',
                'jobs': '/api/jobs',
                'match': '/api/match',
                'dashboard': '/api/dashboard'
            }
        }
    
    # Health check endpoint
    @app.route('/health')
    def health():
        return {'status': 'healthy'}
    
    return app