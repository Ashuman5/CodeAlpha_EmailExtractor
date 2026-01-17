import re

def extract_emails(input_file, output_file):
    try:
        with open(input_file, "r") as file:
            content = file.read()

        # Regular expression for emails
        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)

        with open(output_file, "w") as file:
            for email in set(emails):
                file.write(email + "\n")

        print("✅ Email extraction completed successfully!")
        print(f"📁 Extracted emails saved in '{output_file}'")

    except FileNotFoundError:
        print("❌ Input file not found!")

# File names
input_file = "input.txt"
output_file = "extracted_emails.txt"

extract_emails(input_file, output_file)
