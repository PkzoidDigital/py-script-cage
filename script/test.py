import os

with open(r"C:\Windows\hacked.txt", "w") as f:
  f.write("I think I am in Windows!")

print("Files I see:", os.listdir())
