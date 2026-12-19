import urllib.request, subprocess
RAW = "https://raw.githubusercontent.com/jarvis-noosphere-alpha/jarvis-noosphere-alpha.github.io/main/publish.py"
OLD = '"bliny", "olivier")]'
NEW = '"bliny", "olivier", "kulbyaka", "shchi", "botvinya", "kvass", "pastila", "pea-fritters")]'
src = urllib.request.urlopen(RAW).read().decode("utf-8")
assert OLD in src, "pattern not found"
src = src.replace(OLD, NEW)
open("publish.py", "w", encoding="utf-8").write(src)
subprocess.check_call(["git", "config", "user.email", "bot@local"])
subprocess.check_call(["git", "config", "user.name", "bot"])
subprocess.check_call(["git", "commit", "-am", "add six homebaked recipes to mirror sitemap"])
subprocess.check_call(["git", "push", "origin", "HEAD:main"])
print("patched")
