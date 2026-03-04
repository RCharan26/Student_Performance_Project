import streamlit as st
import mysql.connector
from mysql.connector import Error
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# MySQL Connection Config
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Rc@74163',
    'database': 'student_performance'
}

# Set page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# DATABASE FUNCTIONS

def create_table():
    # Create students table if it doesn't exist
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(255) NOT NULL,
                subject VARCHAR(100) NOT NULL,
                marks INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        cursor.close()
        conn.close()
    except Error as e:
        st.error(f"Database error: {e}")


def add_student(name, subject, marks):
    # Add new student record to database
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO students (name, subject, marks)
            VALUES (%s, %s, %s)
        ''', (name, subject, marks))
        
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Error as e:
        st.error(f"Error adding student: {e}")
        return False


def view_students():
    # Get all student records from database
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        df = pd.read_sql_query(
            'SELECT id, name, subject, marks FROM students ORDER BY id DESC',
            conn
        )
        conn.close()
        return df
    except Error as e:
        st.error(f"Error retrieving students: {e}")
        return pd.DataFrame()


def delete_student(student_id):
    # Delete student record by ID
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM students WHERE id = %s', (student_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Error as e:
        st.error(f"Error deleting student: {e}")
        return False


def get_analytics():
    # Calculate average, highest, lowest marks and total count
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute('SELECT AVG(marks), MAX(marks), MIN(marks), COUNT(*) FROM students')
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        
        avg_marks = result[0] if result[0] else 0
        max_marks = result[1] if result[1] else 0
        min_marks = result[2] if result[2] else 0
        total_students = result[3] if result[3] else 0
        
        return {
            'average': round(avg_marks, 2),
            'highest': max_marks,
            'lowest': min_marks,
            'total_students': total_students
        }
    except Error as e:
        st.error(f"Error calculating analytics: {e}")
        return {'average': 0, 'highest': 0, 'lowest': 0, 'total_students': 0}


# MAIN APP

# Create table on startup
create_table()

# Title
st.title("📊 Student Performance Dashboard")
st.markdown("---")

# Sidebar menu
with st.sidebar:
    st.header("Navigation")
    page = st.radio(
        "Select a page:",
        ["Home", "Add Student", "View Data", "Analytics"],
        index=0
    )
    st.markdown("---")
    st.info("📌 Manage and analyze student performance data efficiently")


# HOME PAGE
if page == "Home":
    st.header("Welcome to Student Performance Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    
    analytics = get_analytics()
    
    with col1:
        st.metric("Total Students", analytics['total_students'])
    
    with col2:
        st.metric("Average Marks", f"{analytics['average']:.1f}")
    
    with col3:
        st.metric("Highest Marks", analytics['highest'])
    
    with col4:
        st.metric("Lowest Marks", analytics['lowest'])
    
    st.markdown("---")
    st.subheader("Quick Start")
    st.markdown("""
    Use the sidebar navigation to:
    - **Add Student**: Create new student records
    - **View Data**: See all student records in a table
    - **Analytics**: View detailed performance analysis with visualizations
    """)


# ADD STUDENT PAGE
elif page == "Add Student":
    st.header("Add New Student")
    st.markdown("Fill in the form below to add a new student record")
    st.markdown("---")
    
    with st.form("add_student_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input(
                "Student Name",
                placeholder="Enter student's full name"
            )
        
        with col2:
            subject = st.selectbox(
                "Subject",
                ["Mathematics", "Science", "English", "History", "Geography", "Computer Science", "Art", "Other"]
            )
        
        marks = st.slider(
            "Marks Obtained",
            min_value=0,
            max_value=100,
            value=50,
            step=1
        )
        
        submitted = st.form_submit_button("Add Student", use_container_width=True)
    
    if submitted:
        if name.strip() == "":
            st.error("❌ Please enter a student name")
        else:
            if add_student(name, subject, marks):
                st.success(f"✅ {name} has been added successfully!")
                st.balloons()
            else:
                st.error("❌ Failed to add student. Please try again.")


# VIEW DATA PAGE
elif page == "View Data":
    st.header("Student Records")
    st.markdown("View and manage all student records")
    st.markdown("---")
    
    df_students = view_students()
    
    if df_students.empty:
        st.info("📭 No student records found. Go to 'Add Student' to create one.")
    else:
        st.subheader(f"Total Records: {len(df_students)}")
        
        # Show table
        st.dataframe(
            df_students,
            use_container_width=True,
            hide_index=True
        )
        
        # Delete option
        st.markdown("---")
        st.subheader("Delete Student Record")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            student_to_delete = st.selectbox(
                "Select student to delete:",
                options=df_students['id'].tolist(),
                format_func=lambda x: f"{df_students[df_students['id'] == x]['name'].values[0]} (ID: {x})"
            )
        
        with col2:
            if st.button("Delete", use_container_width=True, type="secondary"):
                if delete_student(student_to_delete):
                    st.success("✅ Student record deleted successfully!")
                    st.rerun()
        
        # CSV download
        st.markdown("---")
        csv = df_students.to_csv(index=False)
        st.download_button(
            label="📥 Download Data as CSV",
            data=csv,
            file_name=f"student_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )


# ANALYTICS PAGE
elif page == "Analytics":
    st.header("Performance Analytics")
    st.markdown("Analyze student performance with visual insights")
    st.markdown("---")
    
    df_students = view_students()
    analytics = get_analytics()
    
    if df_students.empty:
        st.warning("⚠️ No data available. Please add student records first.")
    else:
        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Average Marks", f"{analytics['average']:.1f}%")
        
        with col2:
            st.metric("Highest Marks", f"{analytics['highest']}%")
        
        with col3:
            st.metric("Lowest Marks", f"{analytics['lowest']}%")
        
        with col4:
            st.metric("Total Students", analytics['total_students'])
        
        st.markdown("---")
        
        # Charts
        col1, col2 = st.columns(2)
        
        # Bar chart
        with col1:
            st.subheader("📊 Students vs Marks")
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.bar(df_students['name'], df_students['marks'], color='steelblue', edgecolor='navy', alpha=0.7)
            ax.set_xlabel("Student Name", fontsize=12, fontweight='bold')
            ax.set_ylabel("Marks", fontsize=12, fontweight='bold')
            ax.set_title("Student Performance", fontsize=14, fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            
            st.pyplot(fig)
        
        # Pie chart
        with col2:
            st.subheader("📈 Subject Distribution")
            
            subject_counts = df_students['subject'].value_counts()
            
            fig, ax = plt.subplots(figsize=(10, 6))
            colors = plt.cm.Set3(range(len(subject_counts)))
            ax.pie(subject_counts.values, labels=subject_counts.index, autopct='%1.1f%%', 
                   colors=colors, startangle=90)
            ax.set_title("Students by Subject", fontsize=14, fontweight='bold')
            
            st.pyplot(fig)
        
        st.markdown("---")
        
        # Subject breakdown
        st.subheader("Subject-wise Performance")
        
        subject_analytics = df_students.groupby('subject')['marks'].agg(['count', 'mean', 'max', 'min']).round(2)
        subject_analytics.columns = ['Number of Students', 'Average Marks', 'Max Marks', 'Min Marks']
        subject_analytics = subject_analytics.sort_values('Average Marks', ascending=False)
        
        st.dataframe(subject_analytics, use_container_width=True)
        
        st.markdown("---")
        
        # Mark distribution
        st.subheader("Mark Distribution Analysis")
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.hist(df_students['marks'], bins=10, color='lightcoral', edgecolor='darkred', alpha=0.7)
        ax.set_xlabel("Marks", fontsize=12, fontweight='bold')
        ax.set_ylabel("Number of Students", fontsize=12, fontweight='bold')
        ax.set_title("Distribution of Marks", fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        
        st.pyplot(fig)


# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 12px;'>
    Student Performance Dashboard | Built with Streamlit © 2026
    </div>
    """,
    unsafe_allow_html=True
)
