from tkinter import *
from tkinter import ttk,filedialog
from pathlib import Path
from PIL import Image,ImageTk

def pick_folder():
    global current_index,current_photo
    folder = filedialog.askdirectory()
    if not folder:
        return
    selected_folder.set(folder)
    path = Path(folder)
    images_files.clear()
    current_index = 0
    for image in sorted(path.iterdir()):
        if image.is_file() and image.suffix.lower() in SUPPORTED_EXTS:
            images_files.append(image)
    update_progress()
    if not images_files:
        image_label.config(image="")
        current_photo = None
        caption_box.delete("1.0", END)
        status_text.set("")
        return
    show_image()

def show_image():
    global current_photo
    img_path = images_files[current_index]
    try:
        with Image.open(img_path) as img:
            img.thumbnail((550,450))
            current_photo = ImageTk.PhotoImage(img.copy())
        image_label.config(image = current_photo)
    except (OSError,ValueError) as error:
        image_label.config(image="")
        current_photo = None
        status_text.set(f"cannot load image {img_path.name}")
        return
    #auto load exisiting txt file
    caption_box.delete("1.0",END)
    txt_path = img_path.with_suffix(".txt")
    if txt_path.exists():
        caption_box.insert("1.0",txt_path.read_text(encoding = "utf-8"))

def prev_image(event=None):
    global current_index
    if images_files and current_index > 0:
        current_index -= 1
        update_progress()
        show_image()
    

def next_image(event=None):
    global current_index
    if images_files and current_index < len(images_files) - 1:
        current_index += 1
        update_progress()
        show_image()

def save_caption(event=None):
    if not images_files:
        return
    img_path = images_files[current_index]
    txt_path = img_path.with_suffix(".txt")

    caption = caption_box.get("1.0",END).strip()
    trigger = trigger_var.get().strip()
    if trigger and not caption.startswith(trigger):
        caption = f"{trigger}, {caption}" if caption else trigger
    txt_path.write_text(caption,encoding = "utf-8")
    status_text.set(f"saved {txt_path.name}")

def update_progress():
    if images_files:
        progress_text.set(f"{current_index + 1} of {len(images_files)}")
    else:
        progress_text.set("images not found in folder")

root = Tk()
root.title("Caption tool")
root.geometry("900x650")

mainframe = ttk.Frame(root,padding=(5,5,15,15))
mainframe.pack(fill=BOTH,expand=True)

#App state and Filtering files 
selected_folder = StringVar()
progress_text = StringVar(value="No folder loaded")
images_files = []
current_index = 0
SUPPORTED_EXTS = (".jpg",".jpeg",".png", ".webp")
current_photo = None
trigger_var = StringVar()
status_text = StringVar(value="")

#widgets
ttk.Button(mainframe,text="Pick folder",command=pick_folder).pack(pady=10)
ttk.Label(mainframe,textvariable=selected_folder).pack(pady=5)
ttk.Label(mainframe,textvariable=progress_text).pack(pady=5)
# pil image tkinter
image_label = ttk.Label(mainframe)
image_label.pack(pady=5)
#trigger word row
trigger_frame = ttk.Frame(mainframe)
trigger_frame.pack(pady=5)
ttk.Label(trigger_frame,text="Trigger Word:").pack(side="left",padx=5)
ttk.Entry(trigger_frame, textvariable= trigger_var, width = 25).pack(side="left")
#multi line caption bx
caption_box = Text(mainframe,height=5,width=70,wrap=WORD)
caption_box.pack(pady=5)

nav_frame = ttk.Frame(mainframe)
nav_frame.pack(pady= 5)
ttk.Button(nav_frame,text="Prev",command=prev_image).pack(side="left", padx=5)
ttk.Button(nav_frame,text="Save",command=save_caption).pack(side="left", padx=5)
ttk.Button(nav_frame,text="Next",command=next_image).pack(side="right", padx=5)
ttk.Label(mainframe,textvariable=status_text).pack(pady=2)

root.bind("<Control-s>",save_caption)
root.bind("<Control-Left>",prev_image)
root.bind("<Control-Right>",next_image)
root.mainloop()
