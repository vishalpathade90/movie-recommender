# Movie Recommender

A simple Flask-based movie recommendation app using content-based similarity.

## Features
- Select a movie from the dropdown
- Get top 5 similar movie recommendations
- Includes sample movie data and serialized model artifacts

## Run locally
1. Create and activate a Python virtual environment
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the app
   ```powershell
   python app.py
   ```
4. Open the app at `http://127.0.0.1:5000`

## Deployment
To push this project to GitHub:

```powershell
cd "c:\Users\vishal\Desktop\movie recommende"
git add .
git commit -m "Initial Flask movie recommender project"
git branch -M main
# create a GitHub repo manually, then add its remote URL:
git remote add origin https://github.com/<your-username>/<repo-name>.git
# push to GitHub
git push -u origin main
```

For Heroku deployment, use the existing `Procfile` and `runtime.txt`.
