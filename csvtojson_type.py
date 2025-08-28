# Convert Tajik vocabulary CSV to separate JSON files for each type.
# For example, one JSON file for nouns, another for verbs, etc.
import csv
import json
import os
from collections import defaultdict

def convert_vocab_to_json_by_type(csv_file_path, output_directory="types"):
    """
    Convert Tajik vocabulary CSV to separate JSON files for each type.
    """
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)
    
    # Dictionary to store words by type
    types_data = defaultdict(list)
    
    try:
        # Read the CSV file
        with open(csv_file_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            
            for row_num, row in enumerate(reader, start=1):
                if len(row) >= 4:  # Ensure we have all required columns
                    try:
                        word_type = row[3].strip().lower()  # Assuming type is in the 4th column
                        tajik_word = row[1].strip()
                        english_word = row[2].strip()
                        
                        # Add word pair to the appropriate type
                        types_data[word_type].append([tajik_word, english_word])
                    except ValueError as e:
                        print(f"Error processing row {row_num}: {e}")
                else:
                    print(f"Row {row_num} has insufficient columns: {len(row)} columns found")
        
        # Create JSON files for each type
        for word_type, words in types_data.items():
            # Create a valid filename by replacing spaces with underscores
            type_id = word_type.replace(" ", "_")
            type_name = word_type.capitalize()
            
            # Create the JSON structure
            type_data = {
                "id": type_id,
                "name": type_name,
                "words": words
            }
            
            # Write to JSON file
            filename = f"{type_id}.json"
            filepath = os.path.join(output_directory, filename)
            
            with open(filepath, 'w', encoding='utf-8') as json_file:
                json.dump(type_data, json_file, ensure_ascii=False, indent=2)
            
            print(f"Created {filename} with {len(words)} words")
        
        print(f"\nSuccessfully created {len(types_data)} type files in '{output_directory}' directory")
    
    except FileNotFoundError:
        print(f"Error: Could not find file '{csv_file_path}'")
    except Exception as e:
        print(f"Error processing file: {e}")

# Example usage:
if __name__ == "__main__":
    # Provide the path to your CSV file here
    convert_vocab_to_json_by_type("first_1000_for_json.csv")


