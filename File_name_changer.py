import os

old_file = os.path.join("C:/Users/Jorge Jr/Downloads", "Eu gerei esse arquivo.pdf")
new_file = os.path.join("C:/Users/Jorge Jr/Downloads", "Atividade 1.pdf")

os.rename(old_file, new_file)

#I'm able to rename a single file from its original name (old_file) to a new one (new_file).
#However, I don't know how to automate this into multiple files. E.g.:
    #file1.pdf, #scanneddocument.pdf, (...), resume.pdf
    #I wanna change each of these to different names, but how?