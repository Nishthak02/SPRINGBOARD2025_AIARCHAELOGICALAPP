import os

# Folder containing your images and txt files
folder = r"C:\Users\Nishtha Kanyal\OneDrive\Desktop\cropfarmlands"

# File extensions you want to rename (images + annotation)
image_extensions = [".jpg", ".jpeg", ".png"]

# Get all files in the folder
files = os.listdir(folder)

# Filter images only
images = [f for f in files if os.path.splitext(f)[1].lower() in image_extensions]
images.sort()  # Sort to rename in order

count = 1
for img in images:
    # Old paths
    img_path = os.path.join(folder, img)
    txt_name = os.path.splitext(img)[0] + ".txt"
    txt_path = os.path.join(folder, txt_name)

    # New names
    new_base = f"NK{count:02d}"  # NK01, NK02, ...
    new_img_name = new_base + os.path.splitext(img)[1].lower()
    new_txt_name = new_base + ".txt"

    # New paths
    new_img_path = os.path.join(folder, new_img_name)
    new_txt_path = os.path.join(folder, new_txt_name)

    # Rename image
    os.rename(img_path, new_img_path)

    # Rename txt if exists
    if os.path.exists(txt_path):
        os.rename(txt_path, new_txt_path)

    print(f"Renamed: {img} -> {new_img_name}, {txt_name} -> {new_txt_name}")
    count += 1

print("✅ Renaming completed.")
