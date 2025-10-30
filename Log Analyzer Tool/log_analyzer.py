import re
import csv
import os

def parse_log_file(log_file_path):
    """
    Parse a log file and extract lines containing 'Error' or 'Failed'.
    Returns a list of dictionaries with error details.
    """
    error_lines = []
    # Regular expression to match common timestamp formats (e.g., 2025-10-24 22:53:45)
    timestamp_pattern = r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}'
    
    try:
        with open(log_file_path, 'r', encoding='utf-8') as file:
            # Debug: Print file content
            print("File content being read:")
            lines = file.readlines()
            print("".join(lines))
            file.seek(0)  # Reset file pointer to start
            for line_number, line in enumerate(file, 1):
                # Check for 'Error' or 'Failed' (case-insensitive)
                if re.search(r'error|failed', line, re.IGNORECASE):
                    print(f"Found match on line {line_number}: {line.strip()}")  # Debug: Print matched lines
                    # Extract timestamp if present
                    timestamp_match = re.search(timestamp_pattern, line)
                    timestamp = timestamp_match.group(0) if timestamp_match else 'No timestamp'
                    
                    # Store error details
                    error_lines.append({
                        'line_number': line_number,
                        'timestamp': timestamp,
                        'message': line.strip()
                    })
                    
        return error_lines
    
    except FileNotFoundError:
        print(f"Error: File '{log_file_path}' not found.")
        return []
    except UnicodeDecodeError:
        print("Error: File encoding issue. Please save the file as UTF-8.")
        return []
    except Exception as e:
        print(f"Error reading file: {str(e)}")
        return []

def export_report(error_lines, output_file='error_report.csv'):
    """
    Export error lines to a CSV report.
    """
    if not error_lines:
        print("No errors found to export.")
        return
    
    # Define CSV headers
    headers = ['Line Number', 'Timestamp', 'Error Message']
    
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=headers)
            writer.writeheader()
            
            for error in error_lines:
                writer.writerow({
                    'Line Number': error['line_number'],
                    'Timestamp': error['timestamp'],
                    'Error Message': error['message']
                })
        print(f"Report exported successfully to '{output_file}'")
    
    except Exception as e:
        print(f"Error exporting report: {str(e)}")

def main():
    """
    Main function to run the log analyzer.
    """
    print("Log Analyzer Tool")
    log_file_path = input("Enter the path to the log file: ")
    
    # Validate file exists and is a text file
    if not os.path.isfile(log_file_path):
        print("Invalid file path. Please provide a valid log file.")
        return
    
    # Parse the log file
    error_lines = parse_log_file(log_file_path)
    
    # Display results
    if error_lines:
        print("\nFound Errors/Failures:")
        print("-" * 50)
        for error in error_lines:
            print(f"Line {error['line_number']} | {error['timestamp']} | {error['message']}")
        print("-" * 50)
        
        # Export report
        export_report(error_lines)
    else:
        print("No errors or failures found in the log file.")

if __name__ == "__main__":
    main()