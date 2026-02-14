# Capture The Flag (CTF) Website - Django

This project is a starter CTF platform for cybersecurity students. It includes:

- Challenge listing page
- Challenge detail + flag submission form
- Scoreboard ranked by total points
- Django admin for managing categories, challenges, and submissions

## Quick start

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Run migrations and create an admin user:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

3. Run the development server:

   ```bash
   python manage.py runserver
   ```


By default, migration `0002_seed_sample_challenge` creates one sample active challenge so the homepage preview is immediately visible after `migrate`.

4. Open:
   - `http://127.0.0.1:8000/` for challenges
   - `http://127.0.0.1:8000/scoreboard/` for scoreboard
   - `http://127.0.0.1:8000/admin/` for admin management

## Suggested next improvements

- User authentication and team accounts
- Hints, challenge attachments, and writeups
- Docker deployment with PostgreSQL and Redis
- API endpoints for a SPA/mobile frontend
