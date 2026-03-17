#!/usr/bin/env python3
"""
Count tokens in text for different LLM models using Hugging Face tokenizers.
"""
import sys
import argparse
from typing import List, Tuple
from tokenizers import Tokenizer

from models import MODELS

# Default tokenizer model when none specified
DEFAULT_MODEL = "gpt2"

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
        "files",
        nargs="*",
        help="Files to tokenize (if none, read from stdin)"
    )
    
    args = parser.parse_args()
    
    # Handle --list-models flag: show available models and exit
    if args.list_models:
        print("Available models for tokenization:")
        for model in MODELS:
            print(f"  {model}")
        return
    
    # Load the tokenizer model from Hugging Face
    try:
        tokenizer = Tokenizer.from_pretrained(args.model)
    except Exception as e:
        print(f"Error loading tokenizer '{args.model}': {e}", file=sys.stderr)
        sys.exit(1)
    
    # Count tokens in the given text using the loaded tokenizer
    def count_tokens(text: str) -> int:
        tokens = tokenizer.encode(text)
        return len(tokens.tokens)
    
    # Determine input source: stdin, single file, or multiple files
    if not args.files:
        # No files provided: read from stdin
        text = sys.stdin.read()
        print(count_tokens(text))
    elif len(args.files) == 1:
        # Single file: print just the count (no filename)
        filepath = args.files[0]
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found", file=sys.stderr)
            sys.exit(1)
        except IOError as e:
            print(f"Error reading '{filepath}': {e}", file=sys.stderr)
            sys.exit(1)
        print(count_tokens(text))
    else:
        # Multiple files: show per-file counts right-aligned, then total
        # First pass: read all files and count tokens
        token_counts: List[Tuple[str, int]] = []
        for filepath in args.files:
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()
            except FileNotFoundError:
                print(f"Error: File '{filepath}' not found", file=sys.stderr)
                sys.exit(1)
            except IOError as e:
                print(f"Error reading '{filepath}': {e}", file=sys.stderr)
                sys.exit(1)
            token_counts.append((filepath, count_tokens(text)))
        
        # Calculate width for right-alignment based on largest count
        width = max(len(str(tc)) for _, tc in token_counts)
        
        # Second pass: print results with right-aligned counts
        total = 0
        for filepath, tc in token_counts:
            print(f"{tc:>{width}}\t{filepath}")
            total += tc
        
        # Print total row, width may be larger if total has more digits
        total_width = max(width, len(str(total)))
        print(f"{total:>{total_width}}\ttotal")

if __name__ == "__main__":
    main()
