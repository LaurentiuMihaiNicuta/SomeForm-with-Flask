# 📮 Flask Contact Form

A small Flask project built to practice **Jinja templating**, **Flask-WTF forms**, and **Bootstrap 5** integration.  
The goal of this project was to improve my understanding of how Jinja blocks, inheritance, and macros work inside a real Flask application.

---

## 🚀 Overview

This project demonstrates:

- Template inheritance using **Jinja2**
- Working with **Flask-WTF** and form validation
- Using **Bootstrap 5** for layout and styling
- Sending emails with Python’s `smtplib`
- Organizing code into separate modules (`server.py`, `email_manager.py`, templates, etc.)
- Handling POST requests and form submission flow

The project was mainly focused on becoming more comfortable with Jinja logic, block structure, and connecting form data to backend logic in Flask.

---

## 🧩 Features

### ✔ Contact Form
Collects:
- Name  
- Email  
- Phone number  
- Message  

Includes validation with:
- `DataRequired`
- `Email`
- `Length`

Rendered using Bootstrap’s `render_form` macro for clean and responsive UI.

---

## 📬 Email Handling

Emails are sent through a separate `EmailManager` class.  
Credentials and sensitive data are stored using environment variables (`.env` file), loaded via `python-dotenv`.

---

## 🛠 Technologies Used

- **Flask**
- **Jinja2**
- **Flask-WTF / WTForms**
- **Bootstrap 5**
- **smtplib**
- **python-dotenv**
- 
## 🎯 Purpose

The main purpose of this project was **learning and practicing**, especially:

- understanding Jinja syntax deeply  
- using blocks, inheritance, and includes  
- integrating forms into templates  
- sending and validating data through Flask  

This is not a production-ready app — it’s a focused exercise to improve my Flask + Jinja workflow.

---

## 🚧 Future Improvements

- Add better phone number validation  
- Use `flash()` messages instead of a separate success page  
- Add error handling for email sending  
- Move forms into a dedicated `forms.py`  
- Improve layout with a custom navbar