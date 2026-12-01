import os

for i in range(10, 20):
    folder = f"knock{i}"

    os.makedirs(folder, exist_ok=True)

    for filename in [f"code{i}.txt", "output.txt", "output_cmd.txt"]:
        path = os.path.join(folder, filename)

        with open(path, "w") as f:
            pass