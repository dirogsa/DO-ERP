import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.utils.security import hash_password

print('hash:', hash_password('admin123'))
