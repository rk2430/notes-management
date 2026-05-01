# database/__init__.py
from database.tables import create_tables
from database.utility import addUser

from .tables import create_tables
from .utility import (
    addUser,
    checkUserStatus,
    getPasswordFromDB,
    updatePassword
)
