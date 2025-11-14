#!/usr/bin/env python
"""
Database diagnostic script to check what fields exist
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dym_lab.settings')
django.setup()

from django.db import connection

def check_table_structure():
    """Check the structure of Professor and Student tables"""
    with connection.cursor() as cursor:
        # Check Professor table
        cursor.execute("""
            SELECT column_name, data_type, is_nullable 
            FROM information_schema.columns 
            WHERE table_name = 'lab_app_professor' 
            ORDER BY ordinal_position;
        """)
        professor_columns = cursor.fetchall()
        
        # Check Student table
        cursor.execute("""
            SELECT column_name, data_type, is_nullable 
            FROM information_schema.columns 
            WHERE table_name = 'lab_app_student' 
            ORDER BY ordinal_position;
        """)
        student_columns = cursor.fetchall()
        
        print("🔍 Database Table Structure Analysis")
        print("=" * 50)
        
        print("\n👨‍🏫 Professor Table (lab_app_professor):")
        for col in professor_columns:
            print(f"   - {col[0]}: {col[1]} (nullable: {col[2]})")
            
        print("\n🎓 Student Table (lab_app_student):")
        for col in student_columns:
            print(f"   - {col[0]}: {col[1]} (nullable: {col[2]})")
            
        # Check if social media fields exist
        professor_fields = [col[0] for col in professor_columns]
        student_fields = [col[0] for col in student_columns]
        
        social_fields = ['github', 'linkedin', 'website', 'google_scholar']
        
        print("\n📱 Social Media Fields Status:")
        for field in social_fields:
            prof_status = "✅" if field in professor_fields else "❌"
            stud_status = "✅" if field in student_fields else "❌"
            print(f"   - {field}: Professor {prof_status}, Student {stud_status}")

if __name__ == "__main__":
    check_table_structure()
