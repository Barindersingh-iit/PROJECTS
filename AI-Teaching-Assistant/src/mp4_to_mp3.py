import os
import subprocess

files=os.listdir('vidos')
os.makedirs('audioss', exist_ok=True)

lec_number=[]
for file in files:
    if 'Lec ' in file and file.endswith('.mp4'):
        #based on the name(title) of the video and the Lec number the audio file is created and named and also saved in audioss file
        lec_n = file.split('Lec ')[1].split('.mp4')[0]
        file_name=file.split('vidssave.com ')[-1].split(' 360P')[0]
        subprocess.run (["ffmpeg",'-i',f"vidos/{file}",f"audioss/{lec_n}_{file_name}.mp3"])