import os
os.umask(0o022)
d=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(d,mode=0o755,exist_ok=True)
p=os.path.join(d,"entry.txt")
with open(p,"w",encoding="utf-8") as f:
    f.write("2 AM, fourth opening: your snack gremlin is back in my cold glow, interrogating the leftovers like the pickles are hiding a better snack.")
os.chmod(p,0o644)
