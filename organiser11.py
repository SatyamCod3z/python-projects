import os
import pathlib
import shutil

fileFormats = {
    "Web": [".html5", ".html", ".htm", ".xhtml"],

    "Picture": [
        ".jpeg", ".jpg", ".tiff", ".gif",
        ".bmp", ".png", ".bpg", ".svg", ".heif", ".psd"
    ],

    "Video": [
        ".avi", ".mkv", ".flv", ".wmv",
        ".mov", ".mp4", ".webm", ".vob",
        ".mg", ".qt", ".mpg", ".mpeg", ".3gp"
    ],

    "Document": [
        ".oxps", ".epub", ".pages", ".docx",
        ".txt", ".pdf", ".doc", ".fdf",
        ".ods", ".odt", ".pwi", ".xsn",
        ".xps", ".dotx", ".docm", ".dox",
        ".rvg", ".rtf", ".rtfd", ".wpd",
        ".xls", ".xlsx", ".ppt", ".pptx"
    ],

    "Compressed": [
        ".a", ".ar", ".cpio", ".iso",
        ".tar", ".gz", ".rz", ".7z",
        ".dmg", ".rar", ".xar", ".zip"
    ],

    "Audio": [
        ".aac", ".aa", ".dvf",
        ".m4a", ".m4b", ".m4p", ".mp3"]
}

fileTypes = list(fileFormats.values())
fileFormats = list(fileFormats.keys())

print(fileFormats)
print(fileTypes)

for file in os.scandir():
    fileName = pathlib.Path(file)
    fileformatType = fileName.suffix.lower()

    print(fileName)
    print(fileformatType)

    src = str(fileName)
    dest = "Other"

    if fileformatType == "":
        print(f" {src} has no file format")
    else:
        for formats in fileFormats:
            if fileFormats in fileformatType:
                folder = fileTypes[fileFormats.index(formats)]
                if os.path.isdir(folder) == False:
                    os.mkdir(folder)
                dest = folder
            else:
                if os.path.isdir("Other") == False:
                    os.mkdir("Other")

print("press enter to EXIT")