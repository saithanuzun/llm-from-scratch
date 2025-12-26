
class char_tokenizer:
    def __init__(self, text):
        chars = sorted(set(text))

        self.itos = ["<PAD>"] + chars
        self.stoi = {c: i for i, c in enumerate(self.itos)}

    def encode(self, text):
        return [self.stoi[c] for c in text]

    def decode(self, ids):
        return "".join(self.itos[i] for i in ids)
