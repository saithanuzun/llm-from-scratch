import os
import urllib.request


def download_tiny_shakespeare():
    url = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
    filename = "tiny_shakespeare.txt"

    if not os.path.exists(filename):
        urllib.request.urlretrieve(url, filename)

    with open("tiny_shakespeare.txt", "r") as f:
        text = f.read()

    return text



