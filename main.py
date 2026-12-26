import os
from operator import mul


class Counts(dict):
    def __missing__(self, token):
        value = int(token)
        self[token] = value
        return value


counts = Counts({str(i).encode(): i for i in range(1, 100)})
input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
fd = os.open(input_dir + "/" + name, os.O_RDONLY)
data = os.read(fd, os.fstat(fd).st_size)
letter_table = bytes.maketrans(b"0123456789\n", b" " * 11)
count_table = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
letters = data.translate(letter_table).split()
tokens = data.translate(count_table).split()
decoded = b"".join(map(mul, letters, map(counts.__getitem__, tokens)))
out_fd = os.open(output_dir + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
written = os.writev(out_fd, (decoded, b"\n"))
if written < len(decoded) + 1:
    os.write(out_fd, (decoded + b"\n")[written:])
os._exit(0)
