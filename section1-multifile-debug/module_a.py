"""
User management module
"""

# BUG 8: This creates circular dependency with module_b

# BUG 9: Wrong import - should use state.increment_count()
from state import increment_count  # Correct import of the function
from module_b import log_analytics


users = []


def add_user():
    """Add a new user"""
    increment_count()
     # This doesn't work!
    
    user_id = len(users) + 1
    users.append(f"User_{user_id}")
    
    # This causes circular import issue
    log_analytics("user_added", user_id)
    
    return user_id


def get_user_list():
    """Get list of all users"""
    return users


def remove_user(user_id):
    """Remove a user"""
    if user_id <= len(users):
        users.pop(user_id - 1)
