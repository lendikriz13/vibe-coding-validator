import os
import pickle
import subprocess

# Security issue: Hardcoded password
API_KEY = "sk-1234567890abcdef"
DATABASE_PASSWORD = "admin123"

def read_user_file(filename):
    # Security issue: Unsafe file operation (path traversal)
    with open("/tmp/" + filename, 'r') as f:
        return f.read()

def execute_command(user_input):
    # Security issue: Command injection vulnerability
    result = subprocess.call(user_input, shell=True)
    return result

def load_data(data):
    # Security issue: Unsafe deserialization
    return pickle.loads(data)

def connect_database():
    # Security issue: SQL injection possible
    username = input("Enter username: ")
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return query

# Code quality issues:
def badly_named_function(x,y,z):
    if x>0:
        if y>0:
            if z>0:
                return x+y+z
            else:
                return 0
        else:
            return 0
    else:
        return 0