import os
import pathlib

# ----------------------------
# Helper function
# ----------------------------
def get_directory_path(__file__in, up_directories=0):
    return str(pathlib.Path(__file__in).parents[up_directories].resolve()).replace("\\", "/")

# ----------------------------
# Split function
# ----------------------------
def split_file(file_path, chunk_size_mb=100):
    chunk_size = chunk_size_mb * 1024 * 1024  # Convert MB to bytes
    file_name = os.path.basename(file_path)
    dir_path = get_directory_path(file_path, 0)  # directory containing the file

    with open(file_path, 'rb') as f:
        chunk_num = 0
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            chunk_file = os.path.join(dir_path, f"{file_name}.part{chunk_num:03d}")
            with open(chunk_file, 'wb') as cf:
                cf.write(chunk)
            print(f"Created chunk: {chunk_file}")
            chunk_num += 1

# ----------------------------
# Reassemble function
# ----------------------------
def reassemble_file(original_file_path):
    dir_path = get_directory_path(original_file_path, 0)
    file_name = os.path.basename(original_file_path)
    part_files = sorted([f for f in os.listdir(dir_path) if f.startswith(file_name) and '.part' in f])

    output_file = os.path.join(dir_path, file_name)
    with open(output_file, 'wb') as out_f:
        for part in part_files:
            part_path = os.path.join(dir_path, part)
            with open(part_path, 'rb') as pf:
                out_f.write(pf.read())
            print(f"Merged chunk: {part_path}")
    print(f"File reassembled as: {output_file}")

# ----------------------------
# Main execution
# ----------------------------
if __name__ == "__main__":
    # ----------------------------
    # Configuration (hardcoded)
    # ----------------------------
    FILE_NAME = "mingw64.zip"
    CHUNK_SIZE_MB = 50  # Chunk size in MB
    MODE = "split"       # Change to "reassemble" to merge the chunks

    dir_path = get_directory_path(FILE_NAME, 0)
    full_path = os.path.join(dir_path, FILE_NAME)

    if MODE == "split":
        split_file(full_path, CHUNK_SIZE_MB)
    elif MODE == "reassemble":
        reassemble_file(full_path)
    else:
        print("MODE must be either 'split' or 'reassemble'")
