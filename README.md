# Tajik Vocabulary Converter

A Python script that converts Tajik vocabulary CSV files into separate JSON files organized by level.

## Overview

This tool takes a CSV file containing Tajik vocabulary words with their English translations and converts them into individual JSON files for each level. Perfect for language learning apps, flashcard systems, or any application that needs structured vocabulary data.

## Input Format

The script expects a CSV file with the following format:
```
1,безеб,ugly
1,ганда,bad
1,гарм,hot
2,арзон,cheap
2,бомаза,tasty
```

**Required columns:**
- Column 1: Level (integer)
- Column 2: Tajik word
- Column 3: English translation

**Note:** The CSV file should have **no header row**.

## Output Format

The script creates separate JSON files for each level:

**Example `level01.json`:**
```json
{
  "id": "level01",
  "name": "Level 1",
  "words": [
    ["безеб", "ugly"],
    ["ганда", "bad"],
    ["гарм", "hot"]
  ]
}
```

## Usage

1. **Prepare your CSV file** with Tajik vocabulary data
2. **Place the CSV file** in the same directory as `csvtojson.py`
3. **Update the script** with your CSV filename:
   ```python
   convert_vocab_to_json("your_vocabulary_file.csv")
   ```
4. **Run the script:**
   ```bash
   python csvtojson.py
   ```

## Output

- Creates a `levels` directory
- Generates JSON files: `level01.json`, `level02.json`, etc.


## Requirements

- Python 3.x
- Standard library modules only (`csv`, `json`, `os`)

## File Structure

```
your-project/
├── convert_vocab.py      # Main script
├── your_vocab_file.csv   # Input CSV file
└── levels/               # Output directory (created automatically)
    ├── level01.json
    ├── level02.json
    └── ...
```

## Troubleshooting

**"Successfully created 0 level files"**
- Check that your CSV file is in the same directory as the script
- Verify the filename in the script matches your actual file
- Ensure your CSV has the correct format (level, tajik, english)

**Encoding Issues**
- The script uses UTF-8 encoding to handle Tajik characters correctly
- Make sure your CSV file is saved in UTF-8 format

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.