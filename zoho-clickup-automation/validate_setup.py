#!/usr/bin/env python3
"""
Setup validation script for Zoho to ClickUp Automation Agent

This script validates that all dependencies and configuration are correct
before running the automation.
"""

import sys
import os
import importlib

def check_python_version():
    """Check Python version compatibility"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} (compatible)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (requires Python 3.7+)")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    print("\nChecking dependencies...")
    
    required_packages = [
        'requests',
        'python-dotenv', 
        'schedule',
        'dataclasses-json'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            # Handle package name differences
            import_name = package
            if package == 'python-dotenv':
                import_name = 'dotenv'
            elif package == 'dataclasses-json':
                import_name = 'dataclasses_json'
                
            importlib.import_module(import_name)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\nTo install missing packages, run:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    return True

def check_project_structure():
    """Check if all required files are present"""
    print("\nChecking project structure...")
    
    required_files = [
        'main.py',
        'automation_agent.py',
        'zoho_client.py',
        'clickup_client.py',
        'categorizer.py',
        'scheduler.py',
        'models.py',
        'config.py',
        'requirements.txt',
        '.env'
    ]
    
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} (missing)")
            missing_files.append(file)
    
    return len(missing_files) == 0

def check_environment_variables():
    """Check if environment variables are configured"""
    print("\nChecking environment variables...")
    
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        print("✗ python-dotenv not installed")
        return False
    
    required_vars = [
        'ZOHO_CLIENT_ID',
        'ZOHO_CLIENT_SECRET',
        'ZOHO_REFRESH_TOKEN', 
        'ZOHO_ORG_ID',
        'CLICKUP_API_TOKEN',
        'CLICKUP_PRODUCT_LIST_ID',
        'CLICKUP_CURRICULUM_LIST_ID',
        'CLICKUP_INSTRUCTOR_LIST_ID'
    ]
    
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value and value != f"your_{var.lower()}_here":
            if "dummy" in value.lower() or "test" in value.lower():
                print(f"⚠ {var} (dummy/test value)")
            else:
                print(f"✓ {var}")
        else:
            print(f"✗ {var} (not set)")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\nMissing environment variables: {', '.join(missing_vars)}")
        print("Please update your .env file with the correct values.")
        return False
    
    return True

def check_imports():
    """Check if all project modules can be imported"""
    print("\nChecking module imports...")
    
    modules = [
        'config',
        'models', 
        'zoho_client',
        'clickup_client',
        'categorizer',
        'automation_agent',
        'scheduler'
    ]
    
    import_errors = []
    
    for module in modules:
        try:
            importlib.import_module(module)
            print(f"✓ {module}")
        except ImportError as e:
            print(f"✗ {module} ({str(e)})")
            import_errors.append(module)
    
    return len(import_errors) == 0

def main():
    """Run all validation checks"""
    print("Zoho to ClickUp Automation - Setup Validation")
    print("=" * 50)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project Structure", check_project_structure),
        ("Environment Variables", check_environment_variables),
        ("Module Imports", check_imports)
    ]
    
    results = []
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"✗ {check_name} failed: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("VALIDATION SUMMARY")
    print("=" * 50)
    
    passed = 0
    for check_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{check_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} checks passed")
    
    if passed == len(results):
        print("\n🎉 Setup validation successful!")
        print("You can now run the automation with:")
        print("  python main.py --validate-only")
        print("  python test_automation.py")
        return True
    else:
        print("\n⚠️  Setup validation failed. Please fix the issues above.")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)