# 🎫 Help Desk Ticketing System

A simple **Help Desk Ticketing System** built with **Flask** and **SQLite** to simulate IT support workflows.  
This project allows users to create, view, and manage support tickets, while admins can assign, update, and resolve issues.

---

## 🚀 Features
- **User-friendly interface** for submitting tickets
- **Admin dashboard** to view and manage all tickets
- **Ticket status tracking** (Open, In Progress, Closed)
- **Authentication system** for users and admins
- **SQLite database** for lightweight storage
- Responsive design for desktop and mobile

---

## 🛠️ Tech Stack
- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite
- **Authentication:** Flask-Login
- **Other:** Flask-WTF, Jinja2 Templates

---

## 📷 Screenshots
| Homepage | Admin Dashboard | Ticket View |
|----------|----------------|-------------|
| ![Homepage](screenshots/home.png) | ![Dashboard](screenshots/add_tickets.png) | ![Ticket](screenshots/edit_ticket.png) |


---

## 📂 Project Structure
helpdesk/
│── app/ # Application package
│ ├── init.py
│ ├── models.py
│ ├── routes.py
│ ├── templates/
│ ├── static/
│── tickets.db # SQLite database
│── run.py # Entry point
│── requirements.txt # Python dependencies
│── README.md # Documentation


---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Priscillagit/helpdesk-ticketing-system.git
   cd helpdesk-ticketing-system

2. **Create a virtual environment**
python -m venv venv
source venv/bin/activate   # For Linux/Mac
venv\Scripts\activate      # For Windows

3. **Install dependencies**
pip install -r requirements.txt


4. **Run the application**
flask run
The app will run at http://127.0.0.1:5000/

🎯 Future Improvements
Email notifications for ticket updates
Role-based access control
Search and filter tickets
API for mobile integration

📜 License
This project is licensed under the MIT License. 

👩‍💻 Author
Priscilla
GitHub: Priscillagit

