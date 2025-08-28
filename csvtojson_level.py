# Convert Tajik vocabulary CSV to separate JSON files for each level.
import csv
import json
import os
from collections import defaultdict

def convert_vocab_to_json_by_level(csv_file_path, output_directory="levels"):
    """
    Convert Tajik vocabulary CSV to separate JSON files for each level.
    """
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)
    
    # Dictionary to store words by level
    levels_data = defaultdict(list)
    
    try:
        # Read the CSV file
        with open(csv_file_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            
            for row_num, row in enumerate(reader, start=1):
                if len(row) >= 3:  # Ensure we have all required columns
                    try:
                        level = int(row[0])
                        tajik_word = row[1].strip()
                        english_word = row[2].strip()
                        
                        # Add word pair to the appropriate level
                        levels_data[level].append([tajik_word, english_word])
                    except ValueError as e:
                        print(f"Error converting level to integer in row {row_num}: {row[0]} - {e}")
                else:
                    print(f"Row {row_num} has insufficient columns: {len(row)} columns found")
        
        # Create JSON files for each level
        for level, words in levels_data.items():
            # Format level number with leading zero (01, 02, etc.)
            level_id = f"level{level:02d}"
            level_name = f"Level {level}"
            
            # Create the JSON structure
            level_data = {
                "id": level_id,
                "name": level_name,
                "words": words
            }
            
            # Write to JSON file
            filename = f"{level_id}.json"
            filepath = os.path.join(output_directory, filename)
            
            with open(filepath, 'w', encoding='utf-8') as json_file:
                json.dump(level_data, json_file, ensure_ascii=False, indent=2)
            
            print(f"Created {filename} with {len(words)} words")
        
        print(f"\nSuccessfully created {len(levels_data)} level files in '{output_directory}' directory")
        
    except FileNotFoundError:
        print(f"Error: Could not find file '{csv_file_path}'")
    except Exception as e:
        print(f"Error processing file: {e}")

# Example usage:
if __name__ == "__main__":
    # Provide the path to your CSV file here
    convert_vocab_to_json_by_level("first_1000_for_json.csv")