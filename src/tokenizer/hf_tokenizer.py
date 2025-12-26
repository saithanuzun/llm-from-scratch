import sentencepiece as spm

spm.SentencePieceTrainer.Train(
    input= "data/tiny_shakespeare.txt",
    model_prefix="../data/tiny_shakespeare.txt",
    model_type= "bpe",
)

spm_tokenizer = spm.SentencePieceProcessor()

spm_ids= spm_tokenizer.Encode("Against the Roman state, whose course will on")
spm_tokens = spm_tokenizer.Encode("Against the Roman state, whose course will on", out_type=str)

print(spm_tokens)
print(spm_ids)