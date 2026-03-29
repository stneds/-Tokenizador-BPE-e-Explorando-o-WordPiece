import collections
import re

def get_stats(vocab):
    pairs = collections.defaultdict(int)
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols)-1):
            pairs[symbols[i], symbols[i+1]] += freq
    return pairs

def merge_vocab(pair, v_in):
    v_out = {}
    # Escapa caracteres especiais para o regex não quebrar
    bigram = re.escape(' '.join(pair))
    p = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
    
    for word in v_in:
        # Substitui o par unido (ex: 'e s' vira 'es') [cite: 97]
        w_out = p.sub(''.join(pair), word)
        v_out[w_out] = v_in[word]
    return v_out