# Tajik Vocabulary Converter

Python scripts that converts Tajik vocabulary CSV files into separate JSON files organized by level (csvtojson_level) or by type (csvtojson_type). 

## Overview

This tool takes a CSV file containing Tajik vocabulary words with their English translations and converts them into individual JSON files for each level, or for each type. Perfect for language learning apps, flashcard systems, or any application that needs structured vocabulary data.

## Input Format

The script expects a CSV file with the following format:
```
1,безеб,ugly,adjective
1,модар,mother,family
1,саг,dog,animal
2,арзон,adjective
2,шутур,camel,animal
```

**Required columns:**
Note: Only the first 3 columns are required for csvtojson_level.py, but having the 4th column won't cause an error. Only columns 2-4 are used in csvtojson_type, but column 1 must have some data.
- Column 1: Level (integer)
- Column 2: Tajik word
- Column 3: English translation
- Column 4: Type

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
2. **Place the CSV file** in the same directory as `csvtojson_level.py` and `csvtojson_type.py`
3. **Update the script** with your CSV filename:
   ```python
   convert_vocab_to_json("your_vocabulary_file.csv")
   ```
4. **Run the desired script:**
   ```bash
   python csvtojson_level.py
   ```
   or
    ```bash
   python csvtojson_type.py
   ```

## Output

- Creates a `levels` directory or a `types` directory.
- Generates JSON files: `level01.json`, `level02.json`, etc. for levels and `adjective.json`, `animal.json`, etc. for types.


## Requirements

- Python 3.x
- Standard library modules only (`csv`, `json`, `os`)

## File Structure

```
your-project/
├── cvstojson_level.py     # Script 1
├── cvstojson_type.py      # Script 2
├── your_vocab_file.csv    # Input CSV file
└── levels/                # Output directory (created automatically)
    ├── level01.json
    ├── level02.json
    └── ...
└── types/                # Output directory (created automatically)
    ├── adjective.json
    ├── animal.json
    └── ...
```

## Troubleshooting

**"Successfully created 0 level files"**
- Check that your CSV file is in the same directory as the script
- Verify the filename in the script matches your actual file
- Ensure your CSV has the correct format (level, tajik, english, type)

**Encoding Issues**
- The script uses UTF-8 encoding to handle Tajik characters correctly
- Make sure your CSV file is saved in UTF-8 format

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.