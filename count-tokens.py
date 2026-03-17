#!/usr/bin/env python3
import sys
import argparse
from tokenizers import Tokenizer

DEFAULT_MODEL = "gpt2"

# A curated list of available models
MODELS = [
    "gpt2",
    "gpt2-medium",
    "gpt2-large",
    "gpt2-xl",
    "bert-base-uncased",
    "bert-base-cased",
    "bert-large-uncased",
    "bert-large-cased",
    "bert-base-multilingual-cased",
    "roberta-base",
    "roberta-large",
    "distilbert-base-uncased",
    "distilbert-base-cased",
    "t5-base",
    "t5-small",
    "t5-large",
    "xlnet-base-cased",
    "xlnet-large-cased",
    "albert-base-v2",
    "albert-large-v2",
    "google/bert_uncased_L-2_H-128_A-2",
    "google/bert_uncased_L-4_H-256_A-4",
    "google/bert_uncased_L-4_H-512_A-8",
    "google/bert_uncased_L-6_H-256_A-4",
    "google/bert_uncased_L-6_H-512_A-8",
    "google/bert_uncased_L-8_H-512_A-8",
    "google/bert_uncased_L-10_H-640_A-12",
    "google/bert_uncased_L-12_H-256_A-4",
    "google/bert_uncased_L-12_H-512_A-8",
    "google/bert_uncased_L-12_H-768_A-12",
    "facebook/bart-base",
    "facebook/bart-large",
    "facebook/opt-125m",
    "facebook/opt-350m",
    "facebook/opt-1.3b",
    "EleutherAI/gpt-neo-125M",
    "EleutherAI/gpt-neo-1.3B",
    "EleutherAI/gpt-j-6b",
    "microsoft/deberta-v3-base",
    "microsoft/deberta-v3-large",
    "xlm-roberta-base",
    "xlm-roberta-large",
    "anthropic/claude-tokenizer",
    "meta-llama/Llama-2-7b-hf",
    "meta-llama/Llama-2-13b-hf",
]

def main():
    parser = argparse.ArgumentParser(
        description="Count tokens in text for different LLM models"
    )
    parser.add_argument(
        "--model",
        type=str,
        default=DEFAULT_MODEL,
        help="Tokenizer model to use (default: "+DEFAULT_MODEL+"). Examples: "+DEFAULT_MODEL+", bert-base-uncased, t5-base"
    )
    parser.add_argument(
        "--list-models",
        action="store_true",
        help="List available models that can be used with --model"
    )
    parser.add_argument(
        "--file",
        type=str,
        help="Read text from file instead of stdin"
    )
    
    args = parser.parse_args()
    
    if args.list_models:
        print("Available models for tokenization:")
        for model in MODELS:
            print(f"  {model}")
        return
    
    # Load tokenizer
    try:
        tokenizer = Tokenizer.from_pretrained(args.model)
    except Exception as e:
        print(f"Error loading tokenizer '{args.model}': {e}", file=sys.stderr)
        sys.exit(1)
    
    # Read text from file or stdin
    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                text = f.read()
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found", file=sys.stderr)
            sys.exit(1)
    else:
        text = sys.stdin.read()
    
    # Count tokens
    tokens = tokenizer.encode(text)
    token_count = len(tokens.tokens)
    
    print(token_count)

if __name__ == "__main__":
    main()
