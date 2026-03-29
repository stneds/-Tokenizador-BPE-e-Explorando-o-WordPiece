from transformers import AutoTokenizer

def run_wordpiece_analysis():
    tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
    
    frase = "Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."
    
    # Segmenta a frase [cite: 111]
    tokens = tokenizer.tokenize(frase)
    
    print("\n--- Tarefa 3: WordPiece (BERT) ---")
    print(f"Tokens resultantes:\n{tokens}") 
    return tokens