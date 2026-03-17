# Count Tokens

A CLI tool to count tokens in text for different LLM models using Hugging Face tokenizers.

## Installation

```bash
pip install -r requirements.txt
```

If you encounter a "externally-managed-environment" error, use:

```bash
pip install -r requirements.txt --break-system-packages
```

## Usage

```bash
# Count tokens from stdin
echo "Hello, world!" | python count-tokens.py

# Use a specific model
echo "Hello, world!" | python count-tokens.py --model bert-base-uncased

# Read from one or more files
python count-tokens.py input.txt
python count-tokens.py file1.txt file2.txt

# List available models
python count-tokens.py --list-models
```

## Options

- `--model MODEL` - Tokenizer model to use (default: gpt2)
- `--list-models` - List all available models
- `files` - One or more files to tokenize (optional, reads from stdin if not provided)
