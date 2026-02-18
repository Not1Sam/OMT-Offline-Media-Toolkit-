import os
import exifread
import ffmpeg




def get_avi_media(path):
    dir=path
    count_avi=0
    for name in os.listdir(dir):
        if name.lower().endswith(".avi"):
            fullpath=os.path.join(dir,name)
            count_avi+=1
            # print(fullpath)
    print("you have: ",count_avi," .avi files")
    
def get_thm_media(path):
    dir=path
    count_thm=0
    for name in os.listdir(dir):
        if name.lower().endswith(".thm"):
            fullpath=os.path.join(dir,name)
            count_thm+=1
            # print(fullpath)
    print("you have: ",count_thm," .THM files")

def get_metadata(thm_path):
    with open(thm_path,'rb') as f:
        tags=exifread.process_file(f)
        date_str=tags.get("EXIF DateTimeOriginal")
        return str(date_str) if date_str else None
    
    
    
    

def media_merge(avi_file,thm_file,mp4_file,creation_date):
    stream=ffmpeg.input(avi_file)
    thumnail=ffmpeg.input(thm_file)
    (
        ffmpeg.output(
            stream,thumnail,mp4_file,
            vcodec='libx264',crf=18,preset='slow',
            acodec='aac',
            **{'map':['0:v','0:a','1']},
            **{'c:v:1':'png','disposition:v:1':'attached_pic'},
            metadata=f"creation_time={creation_date}")
        .run(overwrite_output=True)
    )
    

def main():
    path=os.path.join(os.path.dirname(__file__),"media")
    get_avi_media(path)
    get_thm_media(path)


if __name__== "__main__":
    main()
    
# /home/bingus/Desktop/Projects/OMT/media
