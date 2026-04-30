import sys
import subprocess as s
import os
import random
import string
from pathlib import Path
from multihelper import Task, ArgumentNotGivenError, PrefixFunctionMismatchError, WrongArgumentError, prefix

#-------------------------------------------------------------Start of all API Code------------------------------------------------

class ADBPathFinder():
    class adbpathfinder:
        def recursive_search():
            drives = ''.join(string.ascii_letters)
            for i in drives:
                drivess = Path(i + ":\\")
                if drivess.exists():
                    appnametofind = "adb.exe"
                    for roots, dirs, files in os.walk(drivess):
                        try:
                            if appnametofind in files:
                                global adbp
                                adbp = str(Path(roots).joinpath(appnametofind))
                                return adbp
                        except PermissionError:
                            continue
        def userpathsearch(filename):
            global adbp
            adbp = filename
        def default():
            global adbp
            appnametofind = "adb.exe"
            locations = ["C:\\platform-tools\\", os.path.expandvars("%LOCALAPPDATA%\\Android\\Sdk\\platform-tools\\")]
            for i in locations:
                for roots, dirs, files in os.walk(i):
                    try:
                        if appnametofind in files:
                            global adbp
                            adbp = str(Path(roots).joinpath(appnametofind))
                            return adbp
                    except PermissionError:
                        continue

class FindOutDevices:
    class ADBDeviceFinder():
        @staticmethod
        def FinderNReturn(print_status=False):
            dsc = s.run([adbp, "devices"], capture_output=True, text=True).stdout
            output = dsc.strip().splitlines()
            serial, status = "Unknown", "Not Connected"
            for line in output[1:]:
                if "\t" in line:
                    serial, status = line.split("\t")
                    if print_status: print(f"Serial: {serial}, Status: {status}")
                    else:
                        if serial == "Unknown" and status == "Not Connected":
                            return False
                        elif not serial == "Unknown" and status == "Not Connected":
                            return True
                        else:
                            sys.exit(1)

class ADBBackups:
    @staticmethod
    def AllDeviceBackup():
        print("\nMaking full backup of connected device")
        if FindOutDevices.ADBDeviceFinder.FinderNReturn() == True:
            print("Device is connected, continuing!")
            outputs = s.run([adbp, "shell", r"find /storage/emulated/0 \( -name '*.apk' -o -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' -o -name '*.mp4' -o -name '*.mkv' -o -name '*.3gp' -o -name '*.webm' -o -name '*.ts' -o -name '*.ogg' -o -name '*.flac' -o -name '*.wav' -o -name '*.wma' -o -name '*.aac' \) 2>/dev/null"], text=True, capture_output=True).stdout
            outputss = outputs.splitlines()
            if outputs == "":
                print("Nothing was found, skipping!")
                sys.exit(1)
            else:
                global ADBBackupDirName
                ADBPatchedVarForRandomDirGen = "ADBBackup".join(random.choices(string.ascii_letters, k=2))
                ADBBackupDirName = Path(ADBPatchedVarForRandomDirGen)
                if ADBBackupDirName.exists():
                    if any(ADBBackupDirName.iterdir()):
                        for filename in outputss:
                            s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
                            print(f"Path to BACKUP: {ADBBackupDirName}")
                else:
                    ADBBackupDirName.mkdir()
                    print(f"Path to BACKUP: {ADBBackupDirName}")
    @staticmethod
    def PhotosBackup():
        outputs = s.run([adbp, "shell", r"find /storage/emulated/0 \( -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' \) 2>/dev/null"], text=True, capture_output=True).stdout
        outputss = outputs.splitlines()
        if outputs == "":
            print("Nothing was found, skipping!")
            sys.exit(1)
        else:
            global ADBBackupDirName
            ADBPatchedVarForRandomDirGen = "ADBBackup".join(random.choices(string.ascii_letters, k=2))
            ADBBackupDirName = Path(ADBPatchedVarForRandomDirGen)
            if ADBBackupDirName.exists():
                if any(ADBBackupDirName.iterdir()):
                    for filename in outputss:
                        print(f"Path to BACKUP: {ADBBackupDirName}")
                        s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
            else:
                ADBBackupDirName.mkdir()
            for filename in outputss:
                print(f"Path to BACKUP: {ADBBackupDirName}")
                s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
    @staticmethod
    def PhotosVideosBackup():
        outputs = s.run([adbp, "shell", r"find /storage/emulated/0 \( -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' -o -name '*.mp4' -o -name '*.mkv' -o -name '*.3gp' -o -name '*.webm' -o -name '*.ts' \) 2>/dev/null"], text=True, capture_output=True).stdout
        outputss = outputs.splitlines()
        if outputs == "":
            print("Nothing was found, skipping!")
            sys.exit(1)
        else:
            global ADBBackupDirName
            ADBPatchedVarForRandomDirGen = "ADBBackup".join(random.choices(string.ascii_letters, k=2))
            ADBBackupDirName = Path(ADBPatchedVarForRandomDirGen)
            if ADBBackupDirName.exists():
                if any(ADBBackupDirName.iterdir()):
                    for filename in outputss:
                        print(f"Path to BACKUP: {ADBBackupDirName}")
                        s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
            else:
                ADBBackupDirName.mkdir()
            for filename in outputss:
                print(f"Path to BACKUP: {ADBBackupDirName}")
                s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
    @staticmethod
    def AllMediaBackup():
        outputs = s.run([adbp, "shell", r"find /storage/emulated/0 \( -name '*.png' -o -name '*.jpg' -o -name '*.jpeg' -o -name '*.mp4' -o -name '*.mkv' -o -name '*.3gp' -o -name '*.webm' -o -name '*.ts' -o -name '*.ogg' -o -name '*.flac' -o -name '*.wav' -o -name '*.wma' -o -name '*.aac' \) 2>/dev/null"], text=True, capture_output=True).stdout
        outputss = outputs.splitlines()
        if outputs == "":
            print("Nothing was found, skipping!")
            sys.exit(1)
        else:
            global ADBBackupDirName
            ADBPatchedVarForRandomDirGen = "ADBBackup".join(random.choices(string.ascii_letters, k=2))
            ADBBackupDirName = Path(ADBPatchedVarForRandomDirGen)
            if ADBBackupDirName.exists():
                if any(ADBBackupDirName.iterdir()):
                    for filename in outputss:
                        print(f"Path to BACKUP: {ADBBackupDirName}")                        
                        s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
            else:
                ADBBackupDirName.mkdir()
            for filename in outputss:
                print(f"Path to BACKUP: {ADBBackupDirName}")
                s.run([adbp, "pull", filename, ADBBackupDirName], text=True)
#-----------------------All API Classes Code End-----------------------------------------------------------------------------------

