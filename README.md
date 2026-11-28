# Student Management System

A Python desktop application built with **Tkinter** for managing student records, featuring a custom-styled login interface and CSV-based data handling.

---

## Overview
This project provides a simple graphical interface for administrators to log in and manage student information. The application opens with a custom login window (`Login.py`) and transitions into the main Student Management System dashboard (`SMS.py`) upon successful authentication.

## Key Features
* **Admin Authentication:** Login portal with empty-field validation, credential verification, and status alerts via `tkinter.messagebox`.
* **Custom Desktop UI:** Built with Tkinter and Pillow (`PIL`), featuring a fixed `1280×700` layout, custom background imagery, and icon-labeled input fields.
* **Student Record Management:** Transitions directly into the main management module (`SMS.py`) with CSV support (`fileee.csv`) for storing or exporting student data.

## Tech Stack
* **Language:** Python 3
* **GUI Framework:** Tkinter
* **Image Handling:** Pillow (`PIL` / `ImageTk`)
* **Data Storage:** CSV (`fileee.csv`) *(update if using MySQL/SQLite in `SMS.py`)*

## Screenshots
*(Upload your unzipped screenshots into an `assets/` folder and update the filenames below)*

| Login Screen | Main Dashboard |
| :---: | :---: |
| ![Login Screen](assets/login_screen.png) | ![Dashboard](assets/dashboard.png) |

## Project Structure
```text
Student-Management-System/
├── assets/          # Screenshots for README
├── Login.py         # Application entry point and login GUI
├── SMS.py           # Main Student Management System module
├── fileee.csv       # Student records CSV file
├── LoginBG.jpg      # Login screen background image
├── LOGO.png         # Login form logo
├── Username.png     # Username field icon
├── Password.png     # Password field icon
├── requirements.txt # Python dependencies
└── README.md
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Vanitelu/Student-Management-System.git](https://github.com/Vanitelu/Student-Management-System.git)
   cd Student-Management-System
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python Login.py
   ```

4. **Demo Login Credentials**
   * **Username:** `Vani`
   * **Password:** `0505`

## Author
**Vani Telu**  
[Portfolio](https://vanitelu.github.io/Portfolio/) | [LinkedIn](https://www.linkedin.com/in/vanitelu/) | [GitHub](https://github.com/Vanitelu)
````[cite: 121]
