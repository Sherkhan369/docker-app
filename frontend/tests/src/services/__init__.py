# Services package
# [Task]: Verify api.py exists in this directory or update import path
try:
 from .api import  apiService 
except ImportError:
	# Fallback if api.py doesn't exist yet
	apiService = None

__all__ = ["apiService"]