# 🔍 TruthLens — AI-Powered Fake News Detector

TruthLens is a Django web application that uses a trained Machine Learning model to classify news articles as **REAL** or **FAKE**. Users can register, submit news text, view their detection history, and track their usage stats on a personal dashboard.

---

## ✨ Features

- 🤖 **ML-based detection** — Trained on a large fake news dataset using a TF-IDF vectorizer + classifier
- 👤 **User authentication** — Register, log in, and manage your own history
- 📋 **Detection history** — View all your past predictions with timestamps
- 📊 **Dashboard** — See total checks, fake vs real counts, and average confidence score
- 🚩 **Flag predictions** — Mark suspicious or uncertain results for review
- 🎨 **Clean UI** — Styled with custom CSS and a responsive layout

---

## 🖥️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python 3.13, Django 5.2.5 |
| ML Model | scikit-learn (TF-IDF + classifier), pickle |
| Database | SQLite (development) |
| Frontend | HTML, CSS (custom), Django templates |
| Training data | `fake.csv` (news dataset) |

---

## 📁 Project Structure

```
truthlens/
├── detector/                  # Main Django app
│   ├── ml_model/              # Trained model files
│   │   ├── fake_news_model.pkl
│   │   └── vectorizer.pkl
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── templates/                 # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── detect.html
│   ├── dashboard.html
│   ├── history.html
│   ├── about.html
│   └── registration/
│       ├── login.html
│       └── register.html
├── static/
│   ├── css/style.css
│   └── images/
├── truthlens_project/         # Django project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── train_model.py             # Script to retrain the ML model
├── manage.py
└── db.sqlite3
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip

### 1. Clone the repository

```bash
git clone https://github.com/bhikadiyaom/truthlens.git
cd truthlens
```

### 2. Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django scikit-learn pandas
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (optional, for admin access)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser and go to `http://127.0.0.1:8000/`

---

## 🤖 Retraining the Model

If you want to retrain the ML model on a new dataset:

```bash
python train_model.py
```

This will regenerate `detector/ml_model/fake_news_model.pkl` and `detector/ml_model/vectorizer.pkl`.

---

## 📌 Pages

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/detect/` | Submit news text for analysis |
| `/history/` | View your prediction history |
| `/dashboard/` | View your stats |
| `/about/` | About the project |
| `/register/` | Create an account |
| `/login/` | Log in |

---

## ⚠️ Notes

- The `db.sqlite3` file is included for development convenience. For production, switch to PostgreSQL or another database.
- Never expose `SECRET_KEY` publicly. Use environment variables in production.
- `DEBUG = True` is for development only. Set it to `False` in production.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙋 Author

Made by **Om Bhikadiya** — feel free to connect on [LinkedIn](https://www.linkedin.com/in/bhikadiya-om/).
