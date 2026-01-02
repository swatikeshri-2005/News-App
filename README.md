Django News App

A simple Django-based News Application that fetches and displays the latest headlines using the NewsAPI.
The app uses Django views, templates, and Bootstrap for a clean UI.

📌 Features

Fetches live news using NewsAPI

Displays headline, description, and image

Clean Bootstrap-based UI

Beginner-friendly Django project

Easy to extend with categories (Sports, Tech, India, etc.)

🛠️ Tech Stack

Backend: Python, Django

Frontend: HTML, Bootstrap

API: NewsAPI

Database: SQLite (default Django DB)

📂 Project Structure
Django-News-App/
│
├── manage.py
├── db.sqlite3
├── newsproject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── newsapp/
│   ├── migrations/
│   ├── templates/
│   │   └── index.html
│   ├── views.py
│   ├── apps.py
│   └── models.py
│
└── README.md

🔑 Prerequisites


Python 3.8+

Django installed

NewsAPI key (free)

Get API key from 👉 https://newsapi.org

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/Django-News-App.git
cd Django-News-App

2️⃣ Install dependencies
pip install django
pip install newsapi-python

3️⃣ Add your News API key

Open:

newsapp/views.py


Replace:

api_key='YOUR_API_KEY'

4️⃣ Apply migrations
python manage.py migrate

5️⃣ Run the server
python manage.py runserver


Open in browser:

http://127.0.0.1:8000/

📸 Screenshots

added in files

🚀 Future Enhancements

News category filter

Search functionality

Pagination

User authentication

Deploy to Render / Railway / PythonAnywhere

🤝 Contributing

Pull requests are welcome.
For major changes, please open an issue first.

📄 License

This project is licensed under the MIT License.

👩‍💻 Author

Swati Keshri
