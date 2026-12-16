# ContractIQ

Django + MongoDB + Gemini AI contract risk analyzer.

## Run it
1. Install Python 3.10+ and MongoDB Community Server (make sure it is running on localhost:27017).
2. In this folder:
   python -m venv venv
   venv\Scripts\activate          (Windows)   |   source venv/bin/activate   (Mac/Linux)
   pip install -r requirements.txt
3. Copy .env.example to .env and paste your Gemini key into GEMINI_API_KEY.
4. python manage.py migrate
5. python manage.py runserver
6. Open http://127.0.0.1:8000/

Never upload your .env file to GitHub (.gitignore already blocks it).
