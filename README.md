# 🎓 CampusPlacements

CampusPlacements is a College Placement Management System built using **Flask (Python)**, **HTML**, **CSS**, and **JavaScript**.

It provides an interactive dashboard to manage company placement data, visualize analytics, and track student placements efficiently.

---

## 🚀 Features

### 🔐 Authentication System
- User Login / Signup
- Role-based access (Admin & Student)
- Secure session handling
- Logout functionality

### 🏢 Company Management (Admin)
- Add company details
- Define role, package (LPA), eligibility (CGPA)
- Set visit date
- Enter number of vacancies
- Track number of students placed
- Delete company records
- Download full data in Excel format

### 📊 Interactive Dashboard
- KPI Cards:
  - Total Companies
  - Total Vacancies
  - Total Students Placed
- 📈 Bar Chart (Package Offered by Companies)
- 🥧 Doughnut Chart (Students Placed Distribution)
- Clean and responsive UI
- Vibrant professional color theme

---

## 🛠 Tech Stack

- **Backend:** Python (Flask)
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Data Visualization:** Chart.js
- **Excel Export:** Pandas / OpenPyXL
- **Authentication:** Flask Sessions

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/CampusPlacements.git
cd CampusPlacements
````

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
````

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
````

### 4️⃣ Run the Application

```bash
python app.py
````

### Open in browser:

```bash
http://127.0.0.1:5000/
````

---

## 💡 How It Works

1. Users create an account.
2. Admin logs in to add company placement details.
3. Data is stored in SQLite database.
4. Dashboard dynamically updates:
   - Total placements
   - Vacancies
   - Companies
5. Charts automatically visualize:
   - Package comparison
   - Placement distribution
6. Admin can export full data as Excel.

---

## 📊 Data Visualization

- 📈 **Bar Chart** → Package comparison between companies  
- 🥧 **Doughnut Chart** → Students placed distribution  
- Animated and responsive charts  
- Clean layout aligned with UI theme  

---

## 🎯 Use Case

This system can be used by:

- College Training & Placement Cells  
- University placement departments  
- Academic institutions  
- Student placement tracking  

---

## 📌 Future Improvements

- 📧 Email notifications for new companies  
- 🔍 Filter companies by package or eligibility  
- 📅 Calendar view for upcoming visits  
- 📱 Improved mobile responsiveness  
- 📊 Advanced analytics (average package, highest package)  
- 🔐 Password hashing & enhanced security  

---

## 👨‍💻 Author

Developed by **Pranav Gugale**

If you like this project, consider giving it a ⭐ on GitHub!

---

## 📜 License

This project is built for educational purposes and learning.

---
