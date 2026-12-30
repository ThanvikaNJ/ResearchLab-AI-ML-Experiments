# Synthetic intentionally risky examples for the offline review lab.
import hashlib
import pickle
import subprocess

user_expression = "2 + 2"
result = eval(user_expression)
subprocess.run("echo demo", shell=True)
pickle.loads(b"not-real-pickle-data")
digest = hashlib.md5(b"demo").hexdigest()
api_token = "SYNTHETIC_DEMO_TOKEN_NOT_VALID"
