# CodeAlpha Email Extractor

A Python automation project that extracts email addresses from a text file and saves the unique results into a separate output file.

## Features

- Reads text from `input.txt`
- Finds valid email addresses using regular expressions
- Removes duplicate email addresses
- Saves extracted emails to `extracted_emails.txt`
- Handles missing input files gracefully

## Technologies Used

- Python
- `re` module
- File handling

## Project Structure

```text
email_extractor project/
├── email_extractor.py
├── input.txt
├── extracted_emails.txt
└── Readme.md
```

## How to Run

1. Open the `email_extractor project` folder.
2. Add text containing email addresses to `input.txt`.
3. Run the script:

```bash
python email_extractor.py
```

4. Check `extracted_emails.txt` for the extracted results.

## Example

Input:

```text
Contact us at support@example.com or admin@example.com.
```

Output:

```text
support@example.com
admin@example.com
```

## Author

Ashutosh Tiwari
