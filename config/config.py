from pathlib import Path
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

try:
	BASE_DIR = Path(__file__).resolve().parent.parent
except NameError:
	# __file__ may not be defined in interactive environments (notebooks).
	# Fall back to the current working directory.
	BASE_DIR = Path.cwd()

PROJECT_NAME = os.getenv("PROJECT_NAME", "mutual-fund-data-project")

# Use defaults when environment variables are not set to make the module
# safe to import in interactive environments.
RAW_DATA = BASE_DIR / os.getenv("RAW_DATA", "data/raw")

PROCESSED_DATA = BASE_DIR / os.getenv("PROCESSED_DATA", "data/processed")

# DATABASE can be a relative path like data/database/db.sqlite
DATABASE_PATH = BASE_DIR / os.getenv("DATABASE", "data/database/db.sqlite")

REPORTS_DIR = BASE_DIR / os.getenv("REPORTS", "reports")

LOGS_DIR = BASE_DIR / os.getenv("LOGS", "logs")

# Create folders if they don't exist
# Ensure directories exist (safe to run on import)
for p in (PROCESSED_DATA, REPORTS_DIR, LOGS_DIR):
	try:
		p.mkdir(parents=True, exist_ok=True)
	except Exception:
		# If creation fails (permissions or invalid path), skip silently.
		# Calling code can handle/report this as needed.
		pass