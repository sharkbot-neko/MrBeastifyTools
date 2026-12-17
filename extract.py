import zipfile

with zipfile.ZipFile("MrBeastify.zip", "r") as zf:
  zf.extractall("./exracts")

print("解凍しました。")
