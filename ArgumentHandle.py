import sys
from multihelper import Task, ArgumentNotGivenError
from ADBBackup import ADBBackups, ADBPathFinder
args = sys.argv[1:]

def HelpPrint():
    print("ADBBackup Help called, commands are:"
        "\n--help: Prints this help screen."
        "\n--version: Prints the version."
        "\n--adbpath ADB_PATH_HERE: uses adb at that PATH."
        "\n--recursive_adb_search: Does a full scan of all drives connected to find the ADB Path location."
        "\n--allbackup: Conducts full backup of device."
        "\n--allmediabackup: Does a full media (Photos, Audios, Videos only) backup."
        "\n--photobackup: Does only a photo backup."
        "\n--photovideobackup: Does a Photo+Video backup.")
try:
    if len(sys.argv) < 2:
        Task.ExitWithoutDynamicErrors("Arguments not fully given!\n\nUsage: ADBBackup --<command>")
    elif "--help" in args:
        HelpPrint()
    elif "--version" in args:
        print("ADBBackup 1.0.0"
            "\nCopyright (C) 2026 Alan"
            "\nLicense GPLv3+: GNU GPL version 3 or later <https://gnu.org>."
            "\nThis is free software: you are free to change and redistribute it."
            "\nThere is NO WARRANTY, to the extent permitted by law.")    
    else:
        if "--adbpath" in args:
            ADBPathFinder.adbpathfinder.userpathsearch(args[args.index("--adbpath") + 1])
        elif "--recursive_adb_search" in args:
            ADBPathFinder.adbpathfinder.recursive_search()
        else:
            ADBPathFinder.adbpathfinder.default()

        if "--allbackup" in args: ADBBackups.AllDeviceBackup()
        elif "--allmediabackup" in args: ADBBackups.AllMediaBackup()
        elif "--photobackup" in args: ADBBackups.PhotosBackup()
        elif "--photovideobackup" in args: ADBBackups.PhotosVideosBackup()
except KeyboardInterrupt:
    print("\n\n\nKeyboardInterrupt was caught, EXITING!")
    raise SystemExit