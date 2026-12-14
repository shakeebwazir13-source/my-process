# my-pro
# AI Learning Roadmap Generator 🎓

An AI-powered learning roadmap application built using Python, Streamlit, and Google Gemini AI.

## Features

- Personalized AI learning roadmaps
- Eight learning fields
- Three skill levels
- Four learning durations
- Daily study time selection
- Weekly study plans
- Practical projects
- Free learning resources
- Career opportunities
- TXT download
- PDF download
- Secure Gemini API integration

## Technologies

- Python
- Streamlit
- Google Gemini AI
- Google Gen AI SDK
- ReportLab
- GitHub
- Streamlit Community Cloud

## Project Structure

```text
AI-Learning-Roadmap-Generator/
|
|-- app.py
|-- requirements.txt
|-- README.md
```

## 1. Install Python

Download Python:

https://www.python.org/downloads/

## 2. Install VS Code

https://code.visualstudio.com/

Create a folder named:

AI-Learning-Roadmap-Generator

Create the three project files inside it.

## 3. Create Virtual Environment

Open the VS Code terminal.

Run:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Get Gemini API Key

Visit:

https://aistudio.google.com/

Sign in with your Google account.

Open the API key section.

Create a new API key and copy it.

Keep the API key private.

## 6. Configure API Key

Create a folder:

.streamlit

Inside it create:

secrets.toml

Add:

```toml
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
```

Replace the example with your actual API key.

Never upload this secret to GitHub.

## 7. Run Application

Execute:

```bash
streamlit run app.py
```

Open:

http://localhost:8501

## 8. Upload to GitHub

Create a GitHub account:

https://github.com/

Create a new repository named:

AI-Learning-Roadmap-Generator

Open the terminal in your project folder.

Run:

```bash
git init
```

```bash
git add app.py requirements.txt README.md
```

```bash
git commit -m "Initial project"
```

```bash
git branch -M main
```

Connect your repository:

```bash
git remote add origin https://github.com/YOUR_USERNAME/AI-Learning-Roadmap-Generator.git
```

Push:

```bash
git push -u origin main
```

Replace YOUR_USERNAME with your GitHub username.

## 9. Deploy on Streamlit Community Cloud

Visit:

https://share.streamlit.io/

1. Sign in using GitHub.
2. Click Create App.
3. Select your repository.
4. Select the main branch.
5. Select app.py.
6. Open Advanced Settings.
7. Configure Python 3.11.
8. Open Secrets.
9. Add your Gemini API key.

Use:

```toml
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
```

10. Click Deploy.

Your application will be published online.

## 10. Common Errors

### Missing API Key

Check your Streamlit Secrets configuration.

### Invalid API Key

Generate a new key from Google AI Studio.

### Quota Exceeded

Check your Gemini API usage and limits.

### Module Not Found

Run:

```bash
pip install -r requirements.txt
```

### PDF Error

Run:

```bash
pip install --upgrade reportlab
```

### Model Not Found

Check whether gemini-2.5-flash is available to your API key.

## 11. Final Checklist

- [ ] Python installed
- [ ] Dependencies installed
- [ ] Gemini API key configured
- [ ] Application runs locally
- [ ] Roadmap generation works
- [ ] TXT download works
- [ ] PDF download works
- [ ] GitHub upload completed
- [ ] Streamlit deployment completed

## Project Information

Project: AI Learning Roadmap Generator

Language: Python

Frontend: Streamlit

AI: Google Gemini

Deployment: Streamlit Community Cloud

Source Code: GitHub

Happy Learning! 🚀
cess
