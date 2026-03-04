# Student Performance Dashboard

A comprehensive Streamlit web application for managing and analyzing student performance data with real-time analytics and visualizations.

---

## What is the Task?

The Student Performance Dashboard is designed to help educators and administrators efficiently manage and analyze student academic performance. The task involves:

- **Data Management**: Storing and organizing student information (name, subject, marks) in a centralized MySQL database
- **Performance Tracking**: Recording marks for students across different subjects
- **Analytics & Insights**: Generating real-time statistics and visualizations to understand student performance patterns
- **Data Visualization**: Creating meaningful charts and graphs for better decision-making
- **User-Friendly Interface**: Providing a simple, intuitive web interface for non-technical users

---

## How It Works

### Workflow Overview:

1. **Data Entry** → User adds student records via the "Add Student" form
2. **Storage** → Data is stored in MySQL database with auto-generated student IDs
3. **Management** → View, edit, and delete student records from the "View Data" page
4. **Analysis** → Automatic calculation of performance metrics (average, highest, lowest marks)
5. **Visualization** → Interactive charts display student performance and subject distribution
6. **Export** → Download data as CSV for external analysis

### Step-by-Step Process:

```
User Interface (Streamlit Web App)
         ↓
   Form Input / Navigation
         ↓
  Python Backend Functions
         ↓
   Database Queries (MySQL)
         ↓
  Data Processing (Pandas)
         ↓
  Visualization (Matplotlib)
         ↓
  Display Results to User
```

---

## What Tools Are Used?

### 1. **Streamlit** (v1.28.1)
   - Web framework for building interactive Python applications
   - Handles UI, sidebar navigation, and page management
   - Lightweight and easy to deploy

### 2. **MySQL** (Database)
   - Relational database for storing student records
   - Persistent data storage across sessions
   - Supports complex queries and analytics
   - **Note**: Changed from SQLite for better scalability

### 3. **Python Libraries**
   - **mysql-connector-python** (v8.2.0): Connect and interact with MySQL database
   - **Pandas** (v2.1.3): Data manipulation, filtering, and aggregation
   - **Matplotlib** (v3.8.2): Create professional charts and visualizations

### 4. **Python** (v3.8+)
   - Core programming language
   - Executes business logic and data processing

### Tech Stack Summary:
```
Frontend      → Streamlit Web Interface
Backend       → Python 3.8+
Database      → MySQL Server
Data Handling → Pandas DataFrames
Viz Library   → Matplotlib Charts
```

---

### 1. **Add Student Data**
   - Input fields for student name, subject, and marks
   - Data is stored in SQLite database
   - Subject selection from predefined list

### 2. **View Student Records**
   - Display all student data in an interactive table
   - Delete student records
   - Download data as CSV file

### 3. **Performance Analytics**
   - Average marks calculation
   - Highest and lowest marks display
   - Total student count
   - Subject-wise performance breakdown

### 4. **Data Visualization**
   - Bar chart showing students vs marks
   - Pie chart showing subject distribution
   - Histogram for marks distribution analysis
   - Subject-wise analytics table

### 5. **User-Friendly App Layout**
   - Streamlit sidebar navigation with four main sections:
     - **Home**: Dashboard with key metrics
     - **Add Student**: Form to add new student records
     - **View Data**: Table view with delete and download options
     - **Analytics**: Detailed performance analysis with visualizations

## Database Schema

The MySQL database contains a `students` table with the following fields:
- **id** (INT, Primary Key): Auto-incremented student ID
- **name** (VARCHAR(255)): Student's full name
- **subject** (VARCHAR(100)): Subject name
- **marks** (INT): Marks obtained (0-100)
- **created_at** (TIMESTAMP): Record creation timestamp

Database name: `student_performance`
Table name: `students`

## Installation

### Prerequisites
- Python 3.8 or higher
- MySQL Server (running and accessible)
- MySQL database and user created
- pip (Python package manager)

### Setup Steps

1. **Set up MySQL Database**
   ```bash
   # Create database in MySQL
   CREATE DATABASE student_performance;
   ```
   See [MYSQL_SETUP.md](MYSQL_SETUP.md) for detailed MySQL setup instructions.

2. **Navigate to the project directory**
   ```bash
   cd c:\Users\pmrdr\Desktop\TechWorks\Student_Performance_Project
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

4. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

5. **Update MySQL credentials in app.py**
   Edit the `DB_CONFIG` section in app.py (lines 10-14):
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'user': 'root',
       'password': 'your_actual_password',
       'database': 'student_performance'
   }
   ```

6. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Once all dependencies are installed, run the Streamlit app:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Project Structure

```
Student_Performance_Project/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
└── MYSQL_SETUP.md         # MySQL setup guide
```

## Code Structure

### Database Functions
- `create_table()`: Creates the students table if it doesn't exist
- `add_student(name, subject, marks)`: Adds a new student record
- `view_students()`: Retrieves all student records as a DataFrame
- `delete_student(student_id)`: Deletes a specific student record
- `get_analytics()`: Calculates performance metrics

### App Pages
- **Home**: Dashboard with key statistics
- **Add Student**: Form for creating new records
- **View Data**: Table view with delete and download functionality
- **Analytics**: Interactive visualizations and analysis

## Technologies Used

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Frontend** | Streamlit | 1.28.1 | Web interface & UI |
| **Backend** | Python | 3.8+ | Application logic |
| **Database** | MySQL | 5.7+ | Data persistence |
| **Database Driver** | mysql-connector-python | 8.2.0 | MySQL connectivity |
| **Data Processing** | Pandas | 2.1.3 | Data manipulation & analysis |
| **Visualization** | Matplotlib | 3.8.2 | Charts & graphs |

### Why These Tools?
- **Streamlit**: Fast prototyping, no frontend coding needed, interactive widgets
- **MySQL**: Scalable, relational database, better for production than SQLite
- **Pandas**: Powerful data handling, easy filtering and aggregation
- **Matplotlib**: Professional visualizations, integration with Pandas

## Features in Detail

### Home Page
- Quick statistics display (Total Students, Average Marks, Highest/Lowest Marks)
- Quick start guide

### Add Student Page
- Text input for student name
- Dropdown selection for subject (Mathematics, Science, English, History, Geography, Computer Science, Art, Other)
- Slider for marks (0-100)
- Form submission with validation

### View Data Page
- Interactive table showing all student records
- Student count display
- Delete student functionality with dropdown selection
- CSV download option with timestamp

### Analytics Page
- Key performance metrics
- Bar chart: Students vs Marks
- Pie chart: Subject Distribution
- Subject-wise analytics table (Count, Average, Max, Min)
- Histogram: Mark Distribution

## Usage Tips

1. Start by adding some student records using the "Add Student" page
2. View all records in the "View Data" page
3. Check the "Analytics" page for performance insights
4. Download data as CSV for external analysis
5. Delete records as needed to keep data clean

## Database File

The MySQL database `student_performance` is created on your MySQL server. Data persists across application sessions and is stored in the MySQL server, not as a local file like SQLite.

To backup your data:
```bash
mysqldump -u root -p student_performance > backup.sql
```

To restore from backup:
```bash
mysql -u root -p student_performance < backup.sql
```

## Customization

To modify the application:
- Edit the subject list in the `Add Student` section
- Change visualization colors in the chart sections
- Add more metrics in the analytics page
- Customize the page layout using Streamlit commands

## Troubleshooting

**Issue**: "No module named 'streamlit'"
- Solution: Ensure you've activated the virtual environment and installed requirements with `pip install -r requirements.txt`

**Issue**: "No module named 'mysql'"
- Solution: Install MySQL connector: `pip install mysql-connector-python`

**Issue**: "Can't connect to MySQL server"
- Solution: 
  1. Verify MySQL server is running
  2. Check DB_CONFIG credentials in app.py
  3. Ensure database `student_performance` exists
  4. See [MYSQL_SETUP.md](MYSQL_SETUP.md)

**Issue**: "Unknown database 'student_performance'"
- Solution: Create the database in MySQL using the setup guide

**Issue**: "Access denied for user 'root'@'localhost'"
- Solution: Verify MySQL password in DB_CONFIG matches your MySQL installation

**Issue**: Port already in use
- Solution: Run `streamlit run app.py --server.port=8502` to use a different port

## Future Enhancements

- Student login/authentication
- Teacher dashboard with advanced analytics
- Export reports to PDF
- Search and filter functionality
- Grade distribution by class
- Performance trends over time
- Student comments/notes

## License

This project is open source and available for educational purposes.

---

**Created on**: March 4, 2026
**Version**: 1.0
