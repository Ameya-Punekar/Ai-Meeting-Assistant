# Startup Check Script for Meeting Minutes AI
# Run this before starting the Streamlit app to verify everything is set up correctly

import sys
import subprocess
from pathlib import Path

print("=" * 70)
print("Meeting Minutes AI - Startup Check")
print("=" * 70)
print()

# Check Python version
print("✓ Checking Python version...")
version = sys.version_info
if version.major == 3 and 10 <= version.minor < 14:
    print(f"  ✅ Python {version.major}.{version.minor}.{version.micro} (OK)")
else:
    print(f"  ⚠️  Python {version.major}.{version.minor}.{version.micro} (Warning: Recommended 3.10-3.13)")
print()

# Check required packages
print("✓ Checking required packages...")
required_packages = {
    "streamlit": "streamlit",
    "dotenv": "python-dotenv",
    "google.genai": "google-generativeai",
    "pydub": "pydub",
    "crewai": "crewai",
}

missing_packages = []
for module_name, package_name in required_packages.items():
    try:
        __import__(module_name)
        print(f"  ✅ {package_name}")
    except ImportError:
        print(f"  ❌ {package_name} (MISSING)")
        missing_packages.append(package_name)

print()

# Check for .env file
print("✓ Checking environment configuration...")
env_file = Path(".env")
if env_file.exists():
    print(f"  ✅ .env file found")
    # Check for required keys
    with open(env_file) as f:
        content = f.read()
        if "GEMINI_API_KEY" in content:
            print(f"  ✅ GEMINI_API_KEY configured")
        else:
            print(f"  ⚠️  GEMINI_API_KEY not found in .env")
else:
    print(f"  ⚠️  .env file not found (copy .env.example to .env)")
print()

# Check for Gmail credentials
print("✓ Checking Gmail API credentials...")
creds_file = Path("src/meeting_minutes/crews/gmailcrew/tools/credentials.json")
if creds_file.exists():
    print(f"  ✅ credentials.json found")
else:
    print(f"  ⚠️  credentials.json not found")

token_file = Path("src/meeting_minutes/crews/gmailcrew/tools/token.json")
if token_file.exists():
    print(f"  ✅ token.json found")
else:
    print(f"  ⚠️  token.json not found (will be created on first Gmail use)")
print()

# Check directory structure
print("✓ Checking directory structure...")
required_dirs = [
    "src/meeting_minutes/crews/meeting_minutes_crew",
    "src/meeting_minutes/crews/gmailcrew",
    ".streamlit",
]

for dir_path in required_dirs:
    if Path(dir_path).exists():
        print(f"  ✅ {dir_path}")
    else:
        print(f"  ❌ {dir_path} (MISSING)")
print()

# Summary
print("=" * 70)
if missing_packages:
    print("⚠️  ACTION REQUIRED: Install missing packages")
    print()
    print("Run this command:")
    print(f"  pip install {' '.join(missing_packages)}")
    print()
    print("Or install all requirements:")
    print("  pip install -r requirements.txt")
else:
    print("✅ All checks passed! You can now run:")
    print("  streamlit run app.py")
print("=" * 70)
