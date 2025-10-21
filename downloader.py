# Check you Google Drive download speed. If it is better than your regular download speed, then upload is code in a notebook on https://colab.research.google.com and run it.
# Put "view-source:" (Excluding the quotation marks) in front of your class link.
# Search for "iframe" (Excluding the quotation marks) in the code. You will see a link starting with https://iframe.mediadelivery.net/....
# Copy the link and paste it in the text prompt of the notebook. Then hit enter.
# Select your desired resolution. Hit enter again.
# Enter the file name without extension. Hit enter for the last time.
# The class will be downloaded as an mp4 file. Transfer it to your Google Drive from the file menu. Then download it from Drive.
# IDK why I am unable to directly download the video from the file menu. Do it if you can.
# Enjoy!!!

# REMEMBER, THIS DOWNLOADER IS BUILT ONLY FOR THOSE WHO ARE FACING BUFFERING ISSUES WITH THE CLASSES. I NEVER PROMOTE ANY KIND OF PIRACY.

import requests, re, subprocess, os, multiprocessing

base_headers = {
    "referer": "https://iframe.mediadelivery.net/",
    "User-Agent": ""
}

if not os.path.exists("tmp"):
  os.mkdir("tmp")
os.chdir("tmp")

iframe_link = input("Enter the link you were supposed to collect: ")

response1 = requests.get(iframe_link, headers=base_headers).text

base_url = re.findall('(?<=src=").+(?=/playlist)', response1)[0]

playlist_link = base_url + "/playlist.m3u8"

resp2 = requests.get(playlist_link, headers=base_headers).text

stream_info = re.findall("#EXT-X-STREAM-INF:[^\\r]*", resp2)

resolutions = re.findall("[\\d]+p(?=/)", resp2)

for index, resolution in enumerate(resolutions):
  print(index, resolution)

resolution = int(input("Write the code of your desired resolution: "))

index_link = base_url + "/" + resolutions[resolution]

resp3 = requests.get(index_link + "/video.m3u8", headers=base_headers).text



key_link = re.findall('(?<=URI=").*(?=")', resp3)[0]

resp3 = resp3.replace(key_link, "key.txt")

resp3 = resp3.replace("#EXTM3U\n", "#EXTM3U\n" + stream_info[resolution] + "\n")

open("media.txt", "w").write(resp3)

resp4 = requests.get(index_link + key_link, headers=base_headers).content

key_file = open("key.txt", "wb")
key_file.write(resp4)
key_file.close()

all_videos = re.findall('video[\\d]+.dts', resp3)


name = input("Enter output file name without extension.: ")



print("Downloading...")
def segment_downloader(name):
  segment = requests.get(index_link + "/" + name, headers=base_headers).content
  segment_file = open(name, "wb")
  segment_file.write(segment)
  segment_file.close()
with multiprocessing.Pool(processes=100) as pool:
  pool.map(segment_downloader, all_videos)
print("Merging...")
merge_command = ["ffmpeg", "-allowed_extensions", "ALL", "-i", "media.txt", "-c", "copy", "../" + name + ".mp4" ]
subprocess.run(merge_command)
os.chdir("../")
remove_command = ["rm", "-rf", "tmp"]
subprocess.run(remove_command)
print("Done!")
