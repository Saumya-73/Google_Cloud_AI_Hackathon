# Day 4 - File Navigation and Management

import os

print("CURRENT DIRECTORY:", os.getcwd())

print("\nFILES IN CURRENT DIRECTORY:")
for file in os.listdir():
    print(file)

print("\nFILE NAVIGATION CHECK COMPLETED")