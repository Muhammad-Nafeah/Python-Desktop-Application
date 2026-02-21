==================================
HOSPITAL MANAGEMENT SYSTEM
By: Nafeah
==================================

PROJECT SETUP & INSTALLATION GUIDE

Prerequisites:
- Python 3.10+ (https://python.org)
- SQL Server with Management Studio (SSMS)
- Git (for cloning the repository)

STEP-BY-STEP SETUP INSTRUCTIONS:

1. Clone the Repository (or extract the project folder)
   git clone <repository-url>
   cd HospitalManagementSystem

2. Create a Virtual Environment (Recommended)
   python -m venv venv
   
3. Activate the Virtual Environment
   
   On Windows (Command Prompt):
   venv\Scripts\activate
   
   On Windows (PowerShell):
   venv\Scripts\Activate.ps1
   
   On macOS/Linux:
   source venv/bin/activate

4. Install Required Packages
   pip install -r requirements.txt

5. Setup the Database
   - Open SQL Server Management Studio (SSMS)
   - Run the HospitalDB.sql file to create the database and tables
   - Make sure SQL Server is running before using the application

6. Run the Application
   python main.py

   The login window will appear. Use the credentials below to login.

==================================
LOGIN CREDENTIALS:
==================================
- Username: admin     | Password: admin123
- Username: reception | Password: rec123

==================================
FEATURES & MODULES:
==================================
✓ Doctors Management
✓ Patients Management
✓ Appointments Scheduling
✓ Billing with Invoice Printing
✓ Login Authentication using Users table

==================================
PROJECT STRUCTURE:
==================================
HospitalManagementSystem/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── HospitalDB.sql         # Database setup script
├── README.txt             # This file
├── database/              # Database connection module
├── forms/                 # Form classes (business logic)
├── ui/                    # UI files and generated UI classes
├── tests/                 # Unit tests
└── images/                # Resource images

==================================
TROUBLESHOOTING:
==================================
- Make sure SQL Server is running when using the app
- If you encounter module import errors, ensure all packages in requirements.txt are installed
- For UI-related issues, ensure PySide6 is properly installed

==================================
DEPENDENCIES:
==================================
The project uses the following main packages (see requirements.txt):
- PySide6: GUI framework
- pyodbc: Database connectivity for SQL Server
- requests: HTTP library for API calls

For more details, check requirements.txt
