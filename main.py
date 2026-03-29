from src.bpe_engine import get_stats, merge_vocab
from src.wordpiece_test import run_wordpiece_analysis

vocab = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}

def run_bpe_lab():
    global vocab
    print("--- Tarefa 1 e 2: Loop de Fusão BPE ---")

    for i in range(5):
        pairs = get_stats(vocab)
        if not pairs:
            break
            

        best_pair = max(pairs, key=pairs.get)
        vocab = merge_vocab(best_pair, vocab)
        
        print(f"\nIteração {i + 1}")
        print(f"Par fundido: {best_pair}") 
        print(f"Vocabulário atual: {vocab}")

if __name__ == "__main__":
    run_bpe_lab()
    run_wordpiece_analysis()