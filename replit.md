# Investimento Provador Digital

## Project Overview
A Flask-based investment tracking application that allows multiple users to invest in a digital project. Users can make investments up to their available capital, and the application tracks progress toward a funding goal.

## Recent Changes
- **September 16, 2025**: Imported from GitHub and set up for Replit environment
- Organized Flask project structure (templates/, static/ directories)
- Fixed security vulnerabilities (XSS protection, input validation)
- Set up production deployment with gunicorn
- Configured workflow for port 5000

## Project Architecture
- **Backend**: Flask application (`main`) with investment tracking logic
- **Frontend**: HTML/CSS/JavaScript with real-time investment progress
- **Database**: In-memory storage (suitable for demo/development)
- **Deployment**: Configured for Replit autoscale deployment with gunicorn

## Key Features
- Investment form with validation
- Real-time progress bar
- Investor list with balances
- Portuguese language interface
- Goal: $2,183,500 funding target
- Individual capital: $900,000 per investor

## Technical Setup
- Python 3.11 with Flask framework
- Gunicorn for production serving
- Static assets served via Flask
- Development server on 0.0.0.0:5000
- Production deployment configured with autoscale target