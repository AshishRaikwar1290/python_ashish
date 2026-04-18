# import shutil

# shutil.copy("main.py", "main2.py")
# shutil.copytree(".tutorial", "myTutorial")
# shutil.copytree(".tutorial", "myTutorial")
# shutil.rmtree(".tutorial")

import shutil
import os

if os.path.exists("main.py"):
    shutil.copy("main.py", "main2.py")