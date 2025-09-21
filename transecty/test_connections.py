#!/usr/bin/env python
"""
Test script to verify Django and Supabase connections are working properly.
"""
import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'transecty.settings')
django.setup()

from django.contrib.auth.models import User
from transecty.supabase_client import get_supabase_client, SupabaseService


def test_django_connection():
    """Test Django SQLite database connection"""
    print("=" * 50)
    print("Testing Django Connection...")
    print("=" * 50)

    try:
        # Test basic query
        user_count = User.objects.count()
        print(f"SUCCESS: Django connection works! User count: {user_count}")

        # Test creating a user
        if not User.objects.filter(username='testuser').exists():
            user = User.objects.create_user(
                username='testuser',
                email='test@example.com',
                password='testpass123'
            )
            print(f"SUCCESS: Created test user: {user.username}")
        else:
            print("INFO: Test user already exists")

        return True
    except Exception as e:
        print(f"ERROR: Django connection failed: {e}")
        return False


def test_supabase_connection():
    """Test Supabase client connection"""
    print("\n" + "=" * 50)
    print("Testing Supabase Connection...")
    print("=" * 50)

    try:
        # Test basic client creation
        supabase = get_supabase_client()
        print(f"SUCCESS: Supabase client created for: {supabase.supabase_url}")

        # Test service class
        service = SupabaseService()
        print("SUCCESS: Supabase service class initialized")

        return True
    except Exception as e:
        print(f"ERROR: Supabase connection failed: {e}")
        return False


def main():
    """Run all connection tests"""
    print("EXPENSE MANAGEMENT - DATABASE CONNECTION TESTS")
    print("=" * 60)

    django_ok = test_django_connection()
    supabase_ok = test_supabase_connection()

    print("\n" + "=" * 60)
    print("SUMMARY:")
    print("=" * 60)
    print(f"Django SQLite:     {'✓ WORKING' if django_ok else '✗ FAILED'}")
    print(f"Supabase Client:   {'✓ WORKING' if supabase_ok else '✗ FAILED'}")

    if django_ok and supabase_ok:
        print("\n🎉 All connections are working! Your setup is ready.")
        print("\nNext steps:")
        print("1. Create your expense models")
        print("2. Set up Supabase tables for your data")
        print("3. Build your expense tracking features")
    else:
        print("\n⚠️  Some connections failed. Please check the errors above.")


if __name__ == "__main__":
    main()