import os
def save_text(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,'w',encoding='utf-8') as fh:
        fh.write(txt)
    return path