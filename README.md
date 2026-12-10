# Hugging face
Tool for managing models on Hugging Face.

## Usage
1. In "src/upload.py" and "src/download.py" change with your hugging face username:
```
self.author = "xxx"
```

2. Create a folder inside the model directory with the exact name of your branch and place the model file in that folder.

3. Write on terminal:
```
python3 src/upload.py
```

4. Insert the hugging face token in the terminal and the script will upload the file.<br>
Works similarly to git, only modified files are uploaded (but more fast than git).<br>
If a local file is older than the remote one nothing is uploaded, execute the download first.

5. For download all the model of your hugging face username in the model directory, write on terminal:
```
python3 src/download.py
```

6. Insert the hugging face token in the terminal and the script will download the file (only the missing or modified files) and remove the local file that not exist in remote.<br>
When the download is completed the cache folder is removed, the upload will create it again.
