import os
env_vaiables = os.getenv("MY_NAME","david") # if the variable is not found it will return the default value
os.environ["MY_NAME"] = "david" # set the environment variable
path = os.getenv("path")
print (path)

