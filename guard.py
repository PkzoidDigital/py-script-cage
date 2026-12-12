import builtins
import os
from pathlib import Path

SAFE_FOLDER = Path("./safe_folder").resolve()
SAFE_FOLDER.mkdir(exist_ok=True)

# 1. Save original functions BEFORE replacing them
original_open = builtins.open
orginial_os_lisdir = os.listdir
originaL_os_rename = os.rename

def safe_path(path):
  if str(path) in (".", "", "./", ".\\"):
    return str(SAFE_FOLDER)
  clean_path = Path(path).name
  return str(SAFE_FOLDER / clean_path)

def wrap_file_function(orignal_function):
  def wrapper(file, *args, **kwargs):
    if isinstance(file, (str, Path)):
      file = safe_path(file)
    return orignal_function(file, *args, **kwargs)
  return wrapper

def os_list_patch(file=".", *args, **kwargs):
  if isinstance(file, (str, Path)):
    file = safe_path(file)
  return orginial_os_lisdir(file, *args, **kwargs)

def os_rename_patch(src, dest, *args, **kwargs):
  if isinstance(src, (str, Path)) and isinstance(dest, (str, Path)):
    src = safe_path(src)
    dest = safe_path(dest)
  return originaL_os_rename(src, dest, *args, **kwargs)

# 2. Apply patches
os.listdir = os_list_patch
os.rename = os_rename_patch
builtins.open = wrap_file_function(builtins.open)
os.mkdir = wrap_file_function(os.mkdir)
os.remove = wrap_file_function(os.remove)

# 3. Run external script
def run_sandboxed_script(script_path):
  target = Path(script_path).resolve()  # Renamed from clean_path -> target

  os.chdir(SAFE_FOLDER)

  with original_open(target, "r", encoding="utf-8") as f:
    script_code = f.read()

  print(f"[Guard] Running '{target.name}' inside {SAFE_FOLDER}...\n")

  exec(script_code, {"__name__": "__main__", "__file__": str(target)})

if __name__ == "__main__":
  run_sandboxed_script("./script/test.py")
