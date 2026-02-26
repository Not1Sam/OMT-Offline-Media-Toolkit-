import os
import time
import exifread
import ffmpeg
from collections import deque

def make_stack(path):
    global avi_stack
    global thm_stack
    avi_stack=deque([])
    thm_stack=deque([])

    for name in os.listdir(path):
        if name.lower().endswith(".avi"):
            avi_stack.append(name)
        if name.lower().endswith(".thm"):
            thm_stack.append(name)
        
    avi_stack=sorted(avi_stack)
    thm_stack=sorted(thm_stack)
    
    print("Avi Stack: ")
    print(avi_stack)
    
    print("Thm Stack: ")
    print(thm_stack)
    

def get_metadata(thm_path):
    with open(thm_path, 'rb') as f:
        tags = exifread.process_file(f)
        date_str = tags.get("EXIF DateTimeOriginal")
        if date_str:
            return str(date_str).replace(':', '-', 2)
        return None

def media_merge(avi_file, thm_file, mp4_file, creation_date):
    try:
        # Try using NVIDIA H.264 (NVENC) hardware encoder
        # You may need to install appropriate FFmpeg with nvenc support
        # e.g., on Ubuntu: sudo apt install ffmpeg libnvidia-encode-114 (or similar for your CUDA version)
        # on Arch: pacman -S nvidia-utils (which pulls ffmpeg with nvenc)
        # For more info: https://docs.nvidia.com/video-technologies/video-codec-sdk/ffmpeg-with-nvidia-gpu/
        
        avi = ffmpeg.input(avi_file)
        thm = ffmpeg.input(thm_file)
        
        (
            ffmpeg.output(
                avi.video, avi.audio, thm.video,
                mp4_file,
                **{'c:v:0': 'h264_nvenc'}, # NVIDIA H.264 encoder
                preset='medium', # or p5, p6, p7 for quality/speed tradeoff
                acodec='aac',
                **{'c:v:1': 'png', 'disposition:v:1': 'attached_pic'},
                metadata=f"creation_time={creation_date}"
            )
            .run(overwrite_output=True)
        )
    except ffmpeg.Error as e:
        print(f"Warning: NVIDIA GPU encoding failed or is not available for {avi_file}. Trying CPU encoding...")
        print(f"Error details: {e.stderr.decode() if e.stderr else e}")
        # Fallback to CPU encoding if GPU encoding fails
        avi = ffmpeg.input(avi_file)
        thm = ffmpeg.input(thm_file)
        (
            ffmpeg.output(
                avi.video, avi.audio, thm.video,
                mp4_file,
                **{'c:v:0': 'libx264'},
                crf=18,
                preset='medium',
                acodec='aac',
                **{'c:v:1': 'png', 'disposition:v:1': 'attached_pic'},
                metadata=f"creation_time={creation_date}"
            )
            .run(overwrite_output=True)
        )
    return mp4_file

def merge(media_path, output_path):
    thm_map = {os.path.splitext(thm)[0]: thm for thm in thm_stack}
    
    existing_vids = [f for f in os.listdir(media_path) if f.startswith("vid") and f.endswith(".avi")]
    file_number = 0
    if existing_vids:
        try:
            file_number = max([int(f[3:-4]) for f in existing_vids if f[3:-4].isdigit()]) + 1
        except ValueError:
            file_number = 0

    for avi_file_name in avi_stack:
        if avi_file_name.lower().startswith("vid"):
            continue
            
        base_name = os.path.splitext(avi_file_name)[0]
        if base_name in thm_map:
            thm_file_name = thm_map[base_name]
            
            full_avi_path = os.path.join(media_path, avi_file_name)
            full_thm_path = os.path.join(media_path, thm_file_name)
            
            creation_date = get_metadata(full_thm_path)
            if not creation_date:
                creation_date = time.ctime()

            output_mp4_name = f"{base_name}.mp4"
            full_mp4_path = os.path.join(output_path, output_mp4_name)
            
            print(f"Processing: {avi_file_name} -> {output_mp4_name}")
            try:
                media_merge(full_avi_path, full_thm_path, full_mp4_path, creation_date)
                
                new_avi_name = os.path.join(media_path, f"vid{file_number}.avi")
                new_thm_name = os.path.join(media_path, f"thm{file_number}.thm")
                
                os.rename(full_avi_path, new_avi_name)
                os.rename(full_thm_path, new_thm_name)
                
                print(f"Renamed to: vid{file_number}.avi and thm{file_number}.thm")
                file_number += 1
            except ffmpeg.Error as e:
                print(f"Error processing {avi_file_name}")
                if e.stderr:
                    print(e.stderr.decode())

def main():
    media_path = os.path.join(os.path.dirname(__file__), "media")
    output_path = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_path, exist_ok=True)
    make_stack(media_path)
    merge(media_path, output_path)
        

if __name__== "__main__":
    main()
