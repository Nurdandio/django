# A small account website

## What is this project?

Imagine a little clubhouse website. A person can make an account, come back and
sign in, and change the details on their profile. This project is a small
example of how a website can do those things.

For grown-ups: it is a Python web application built with Django. The website
has registration, login, and profile pages. It saves account data in a
SQLite database file named `db.sqlite3`.

## What tools does it use?

- **Python** is the language used to write the project.
- **Django** is the main library (a ready-made toolbox) that helps build the
  website and manage user accounts, forms, and pages.
- **SQLite** is the small database used to store data. It comes with Python,
  so there is no separate database server to install.
- **HTML templates** describe what the pages look like.

The project does not include a dependency list, so the steps below install
Django directly.

## Run it on macOS

Install Python 3 if it is not already installed. In Terminal, go to the
project's `blog_project` folder and run:

```sh
cd path/to/django/blog_project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Django
python manage.py migrate
python manage.py runserver
```

## Run it on Windows

Install Python 3 if it is not already installed. Open PowerShell in the
project's `blog_project` folder and run:

```powershell
cd \django\blog_project
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django
python manage.py migrate
python manage.py runserver
```

If PowerShell says that script activation is blocked, open Command Prompt
instead and activate the environment with
`.venv\Scripts\activate.bat`. Then run the same `python` commands shown above.

## Open the website

While the development server is running, visit
[http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser. You can
create an account, sign in, and visit your profile. Stop the server by pressing
`Ctrl+C` in the terminal.

These steps run a local development website on your own computer; they do not
publish it on the internet.
