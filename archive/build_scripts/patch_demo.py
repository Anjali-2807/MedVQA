with open("demo_inference.py", "r") as f:
    code = f.read()

# Patch run_inference
old_code_1 = """    if image_path and os.path.exists(image_path):"""
new_code_1 = """    if image_path:
        image_path = os.path.expanduser(image_path.strip("'\\\""))
    if image_path and os.path.exists(image_path):"""

code = code.replace(old_code_1, new_code_1, 1)

# Patch interactive_mode
old_code_2 = """            if not img_input:
                img_input = DATASET_INFO[current_ds]["default_sample"]

            if not os.path.exists(img_input):"""

new_code_2 = """            if not img_input:
                img_input = DATASET_INFO[current_ds]["default_sample"]
            else:
                img_input = os.path.expanduser(img_input.strip("'\\\""))

            if not os.path.exists(img_input):"""

code = code.replace(old_code_2, new_code_2, 1)

with open("demo_inference.py", "w") as f:
    f.write(code)

print("demo_inference.py patched successfully.")
