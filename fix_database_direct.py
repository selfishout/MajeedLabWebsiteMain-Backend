#!/usr/bin/env python
"""
Direct database fix script - adds missing social media columns to Professor table
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dym_lab.settings')
django.setup()

from django.db import connection

def fix_professor_table():
    """Add missing social media columns to Professor table"""
    with connection.cursor() as cursor:
        try:
            print("🔧 Adding missing social media columns to Professor table...")
            
            # Add github column
            cursor.execute("""
                ALTER TABLE lab_app_professor 
                ADD COLUMN IF NOT EXISTS github VARCHAR(200);
            """)
            print("✅ Added github column")
            
            # Add linkedin column
            cursor.execute("""
                ALTER TABLE lab_app_professor 
                ADD COLUMN IF NOT EXISTS linkedin VARCHAR(200);
            """)
            print("✅ Added linkedin column")
            
            # Add website column
            cursor.execute("""
                ALTER TABLE lab_app_professor 
                ADD COLUMN IF NOT EXISTS website VARCHAR(200);
            """)
            print("✅ Added website column")
            
            # Add google_scholar column
            cursor.execute("""
                ALTER TABLE lab_app_professor 
                ADD COLUMN IF NOT EXISTS google_scholar VARCHAR(200);
            """)
            print("✅ Added google_scholar column")
            
            print("\n🎉 Professor table fixed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Error fixing Professor table: {e}")
            return False

def verify_fix():
    """Verify that the columns were added successfully"""
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT column_name, data_type, is_nullable 
            FROM information_schema.columns 
            WHERE table_name = 'lab_app_professor' 
            AND column_name IN ('github', 'linkedin', 'website', 'google_scholar')
            ORDER BY column_name;
        """)
        columns = cursor.fetchall()
        
        print("\n🔍 Verification - New columns in Professor table:")
        for col in columns:
            print(f"   - {col[0]}: {col[1]} (nullable: {col[2]})")
        
        return len(columns) == 4

if __name__ == "__main__":
    print("🚀 Starting direct database fix...")
    
    # Fix the Professor table
    if fix_professor_table():
        # Verify the fix
        if verify_fix():
            print("\n✅ All social media columns added successfully!")
            print("🎯 You can now run the data restoration script:")
            print("   python restore_data.py")
        else:
            print("\n❌ Verification failed - some columns may be missing")
    else:
        print("\n❌ Database fix failed")
