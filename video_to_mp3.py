#convert videos to mp3
import os
import subprocess

files=os.listdir("videos")

for file in files:
    
    tutorial_number=file.replace("video","").replace(".mp4","")
    
    print(tutorial_number,file)
    #file_name=file.split(" | ")[0]
    print(tutorial_number)
    subprocess.run(["ffmpeg", "-i",f"videos/{file}",f"audios/{tutorial_number}.mp3"])