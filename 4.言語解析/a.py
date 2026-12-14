import os

for i in range(30, 40):
    folder = f"knock{i}"

    os.makedirs(folder, exist_ok=True)

    for filename in [f"code{i}.txt", "output.txt"]:
        path = os.path.join(folder, filename)

        with open(path, "w") as f:
            pass