# ReBelong – Lost & Found Portal

**Every lost thing deserves a way home.**

ReBelong is a web-based Lost & Found Portal built with Django. It helps people report lost and found belongings, discover reported items, and connect with item owners to help reunite people with their belongings.

## ✨ Features

- **User Authentication** – Register, log in, and log out securely.
- **Report an Item** – Submit lost or found item reports with descriptions, dates, locations, and images.
- **Browse Items** – View reported items on the homepage.
- **Search & Filter** – Find items using search and filtering options.
- **Sorting** – Sort reports based on item dates.
- **Item Details** – View complete information about a reported item.
- **My Reports** – Manage your submitted reports.
- **Edit & Delete Reports** – Update or remove your reports.
- **Return Status** – Mark an item as returned.
- **User Profile** – Update profile details and profile pictures.
- **Contact Owner** – Contact the item owner through email.
- **Password Reset** – Reset your password using an OTP verification flow.
- **Pagination** – Browse reports across multiple pages.

## 🛠️ Technologies Used

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML, CSS |
| UI Framework | Bootstrap 5 |
| Database | SQLite |
| Development Tools | Visual Studio Code, Git, GitHub |

## 📸 Screenshots

Screenshots of the application will be added here.

| Page | Preview |
|---|---|
| Homepage | `screenshots/homepage.png` |
| Login | `screenshots/login.png` |
| Registration | `screenshots/register.png` |
| Report an Item | `screenshots/report-item.png` |
| My Reports | `screenshots/my-reports.png` |
| Item Details | `screenshots/item-details.png` |
| User Profile | `screenshots/profile.png` |

## 🚀 Getting Started

Follow these steps to run ReBelong locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd ReBelong
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install django pillow
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Open the Application

Visit:

```text
http://127.0.0.1:8000/
```

## 📁 Project Structure

```text
ReBelong/
│
├── items/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── ...
│
├── rebelong_project/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── report_item.html
│   ├── my_reports.html
│   ├── item_detail.html
│   ├── profile.html
│   ├── password_reset.html
│   ├── verify_otp.html
│   └── reset_new_password.html
│
├── media/
├── static/
├── manage.py
└── README.md
```

## 🎯 Project Objective

The main objective of ReBelong is to provide a simple and accessible platform where people can report lost and found belongings, search for matching reports, and communicate with owners.

The platform aims to make the process of finding lost belongings easier through a user-friendly interface and organized report management.

## 👩‍💻 Developer

**Battu Naga Roopini**

- GitHub: https://github.com/NagaRoopini
- LinkedIn: https://www.linkedin.com/in/naga-roopini/

---

*ReBelong – Every lost thing deserves a way home.*