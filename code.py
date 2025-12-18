import os
import time

# IGNORE these system files so we don't try to send our own code!
SYSTEM_FILES = ["code.py", "boot_out.txt", "lib", ".metadata_never_index", "System Volume Information"]

print("--- SYSTEM STARTUP ---")
print("Scanning for existing files to process...")

# 1. Get a list of all files currently on the drive
all_files = os.listdir("/")

for filename in all_files:
    # 2. Filter out system files
    if filename in SYSTEM_FILES:
        continue
    
    # 3. If it looks like a text file, process it!
    if filename.endswith(".txt"):
        print(f"TARGET FOUND: {filename}")
        
        try:
            with open(filename, "r") as f:
                content = f.read()
                print(f"--- READING {filename} ---")
                print(content)
                print("--- END OF FILE ---")
                
            # OPTIONAL: Rename the file so we don't send it again next time
            # os.rename(filename, filename + ".sent")
            # print("File marked as sent.")
            
        except Exception as e:
            print(f"Could not read file: {e}")

print("Startup scan complete. Watching for new files...")

# 4. Continue watching for new files (in case no reboot happens)
known_files = set(all_files)

while True:
    current_files = set(os.listdir("/"))
    new_files = current_files - known_files
    
    for filename in new_files:
        if filename not in SYSTEM_FILES and filename.endswith(".txt"):
             print(f"NEW TARGET DETECTED: {filename}")
             # (We would add the read logic here too)
             
    known_files = current_files
    time.sleep(2)
