import os

def rm_all_files(path):
    for path, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(path, file)
            os.remove(file_path)

def rm_dirs(path):
    for path, dirs, files in os.walk(path):
        for dir in dirs:
            dir_path = os.path.join(path, dir)
            os.rmdir(dir_path)


def rm_debug():
    for path, dirs, files in os.walk('.'):
        for dir in dirs:
            if dir == "Debug":
                debug_dir_path = os.path.join(path,dir)
                rm_all_files(debug_dir_path)
                rm_dirs(debug_dir_path)
                os.rmdir(debug_dir_path)



if __name__ == "__main__":
    rm_debug()