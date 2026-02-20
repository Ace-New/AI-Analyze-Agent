import os
import pandas as pd
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


def load_csv_data(file_path):
    try:
        data = pd.read_csv(file_path)
        print(f"Loaded {len(data)} rows from {file_path}")
        return data
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return None
    except Exception as e:
        print(f"Error loading CSV file: {e}")
        return None


def convert_to_text(data):
    text = "SALES DATA:\n\n"
    text += data.to_string(index=False)
    text += f"\n\nTotal Rows: {len(data)}"
    return text


def create_analysis_prompt(data_text):
    prompt = f"""
You are an expert business analyst. Please provide a comprehensive analysis including:
1. SUMMARY STATISTICS
2. PRODUCT ANALYSIS
3. TRENDS AND PATTERNS

Here is the sales data: {data_text}

Please summarize key findings, trends, and any notable observations from the data.
"""
    return prompt


def analyze_with_claude(prompt, api_key):
    try:
        client = Anthropic(api_key=api_key)
        print("Sending analysis prompt to Claude...")
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2048,
            messages=[{"role": "user", "content": prompt}],
        )
        analysis = response.content[0].text
        return analysis
    except Exception as e:
        print(f"error calling Claude API: {e}")
        return None


def save_report(analysis, output_file):
    try:
        with open(output_file, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("SALES DATA ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")
            f.write(analysis + "\n\n")
            f.write("=" * 80 + "\nEnd of Report\n" + "=" * 80 + "\n")
        print(f"\nReport saved to {output_file}")
    except Exception as e:
        print(f"Error saving report: {e}")


def main():
    print("=" * 80)
    print("CSV ANALYSIS AGENT")
    print("=" * 80)

    # Step 1: load CSV data
    csv_file = "sales_data.csv"
    data = load_csv_data(csv_file)
    if data is None:
        print("Exiting due to data loading error.")
        return

    # Step 2: convert data to text
    data_text = convert_to_text(data)

    # Step 3: create analysis prompt for Claude
    prompt = create_analysis_prompt(data_text)

    # Step 4: get API key from environment
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("API key not found")
        return

    # Step 5: analyze with Claude
    analysis = analyze_with_claude(prompt, api_key)
    if analysis is None:
        print("Analysis failed to generate analysis.")
        return

    print("\nAnalysis generated successfully.")

    # Step 6: save report to file
    output_file = "Sales_Analysis_Report.txt"
    save_report(analysis, output_file)
    print("\nANALYSIS FILE SAVED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
