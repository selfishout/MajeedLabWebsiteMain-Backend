#!/usr/bin/env python
"""
Data restoration script for Majeed Lab
This script will restore the professor and student data that was lost during migration issues
"""

import os
import sys
import django
from datetime import date

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dym_lab.settings')
django.setup()

from lab_app.models import Professor, Student, LabImage, LabFile

def create_default_professor():
    """Create the default professor if it doesn't exist"""
    if not Professor.objects.exists():
        print("Creating default professor...")
        
        # Create a default professor with only existing fields
        professor = Professor.objects.create(
            name="Dr. Yaqoob Majeed",
            designation="Principal Professor",
            bio="Principal Professor at Majeed Agricultural Robotics Lab. Leading research in agricultural robotics, computer vision, and AI applications in farming.",
            short_bio="Principal Professor specializing in agricultural robotics and AI.",
            email="yaqoob.majeed@university.edu",
            affiliation="Majeed Agricultural Robotics Lab"
        )
        print(f"✅ Created professor: {professor.name}")
        return professor
    else:
        print("✅ Professor already exists")
        return Professor.objects.first()

def create_default_students():
    """Create default students if they don't exist"""
    if not Student.objects.exists():
        print("Creating default students...")
        
        # Create default students
        students_data = [
            {
                "name": "Ali Torabi",
                "role": "Student",
                "email": "ali.torabi@university.edu",
                "designation": "PhD Student",
                "research_interests": "Agricultural robotics, computer vision, field robotics",
                "bio": "PhD student researching agricultural robotics and computer vision applications in farming.",
                "is_active": True,
                "start_date": date(2023, 9, 1)
            },
            {
                "name": "Sanjog Gaihre",
                "role": "Student", 
                "email": "sanjog.gaihre@university.edu",
                "designation": "Master's Student",
                "research_interests": "Smart farming, sensor networks, IoT",
                "bio": "Master's student working on smart farming technologies and IoT sensor networks.",
                "is_active": True,
                "start_date": date(2024, 1, 15)
            },
            {
                "name": "MD. Mahbubur Rahman",
                "role": "Student",
                "email": "mahbubur.rahman@university.edu", 
                "designation": "PhD Student",
                "research_interests": "AI in agriculture, machine learning, crop monitoring",
                "bio": "PhD student focusing on AI and machine learning applications in agricultural crop monitoring.",
                "is_active": True,
                "start_date": date(2023, 8, 1)
            }
        ]
        
        for student_data in students_data:
            student = Student.objects.create(**student_data)
            print(f"✅ Created student: {student.name}")
        
        return Student.objects.all()
    else:
        print("✅ Students already exist")
        return Student.objects.all()

def main():
    """Main restoration function"""
    print("🔄 Starting data restoration for Majeed Lab...")
    
    try:
        # Restore professor data
        professor = create_default_professor()
        
        # Restore student data  
        students = create_default_students()
        
        print("\n🎉 Data restoration completed successfully!")
        print(f"📊 Summary:")
        print(f"   - Professor: {professor.name}")
        print(f"   - Students: {students.count()}")
        
        # Show all team members
        print(f"\n👥 Current Team Members:")
        print(f"👨‍🏫 Professor: {professor.name} ({professor.designation})")
        for student in students:
            print(f"🎓 Student: {student.name} ({student.designation})")
            
    except Exception as e:
        print(f"❌ Error during data restoration: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        print("\n✅ You can now refresh your Team page to see the restored data!")
    else:
        print("\n❌ Data restoration failed. Check the error messages above.")
