import os
import shutil

source="C:/Users/dell/Downloads/webdownloadedimages"
destiny="C:/Users/dell/Desktop/webimages"

os.makedirs(destiny,exist_ok=True)

for filename in os.listdir(source):
    if filename.lower().endswith('.jpeg'):
        s_path=os.path.join(source,filename)
        d_path=os.path.join(destiny,filename)

        shutil.move(s_path,d_path)
        print(f"{filename} moved")

print("✅ All JPG files moved successfully!")