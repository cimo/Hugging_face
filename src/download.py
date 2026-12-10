import sys
import os
import shutil
import getpass
import hashlib
from huggingface_hub import HfApi
from huggingface_hub.hf_api import RepoFile

sys.dont_write_bytecode = True

class HuggingFaceDownload:
    def _hashFile(self, pathFile, isLfs):
        if isLfs == True:
            hashObject = hashlib.sha256()
        else:
            hashObject = hashlib.sha1()
            hashObject.update(f"blob {os.path.getsize(pathFile)}\0".encode())

        with open(pathFile, "rb") as file:
            chunk = file.read(1024 * 1024)

            while chunk:
                hashObject.update(chunk)

                chunk = file.read(1024 * 1024)

        return hashObject.hexdigest()

    def _downloadCheck(self, pathFile, remoteFile):
        if os.path.isfile(pathFile) == False:
            return True

        if remoteFile.lfs:
            if self._hashFile(pathFile, True) != remoteFile.lfs.sha256:
                return True
        else:
            if self._hashFile(pathFile, False) != remoteFile.blob_id:
                return True

        return False

    def execute(self):
        modelList = list(self.api.list_models(author=self.author))

        for a in range(len(modelList)):
            repositoryId = modelList[a].id
            pathRepository = f"{self.pathModel}{repositoryId.split('/')[1]}/"
            remoteFileList = []

            for entry in self.api.list_repo_tree(repo_id=repositoryId, repo_type="model", recursive=True):
                if isinstance(entry, RepoFile):
                    remoteFileList.append(entry.path)

                    if self._downloadCheck(f"{pathRepository}{entry.path}", entry) == True:
                        print(f"Download {repositoryId}: {entry.path}")

                        self.api.hf_hub_download(
                            repo_id=repositoryId,
                            filename=entry.path,
                            repo_type="model",
                            local_dir=pathRepository
                        )

            if os.path.isdir(f"{pathRepository}.cache"):
                shutil.rmtree(f"{pathRepository}.cache")

            for pathCurrent, directoryWalkList, fileList in os.walk(pathRepository):
                if ".git" in directoryWalkList:
                    directoryWalkList.remove(".git")

                for b in range(len(fileList)):
                    pathFile = os.path.join(pathCurrent, fileList[b])
                    pathRelative = os.path.relpath(pathFile, pathRepository)

                    if pathRelative not in remoteFileList:
                        print(f"Remove {repositoryId}: {pathRelative}")

                        os.remove(pathFile)

        if os.path.isdir(self.pathCache):
            shutil.rmtree(self.pathCache)

        print("Download completed.")

    def __init__(self):
        self.author = "cimo001"
        self.pathSrc = f"{os.path.dirname(os.path.abspath(__file__))}/"
        self.pathModel = f"{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/model/"
        self.pathCache = f"{self.pathSrc}cache/"

        self.token = getpass.getpass("Insert your token: ")
        self.api = HfApi(token=self.token)

huggingFaceDownload = HuggingFaceDownload()
huggingFaceDownload.execute()
