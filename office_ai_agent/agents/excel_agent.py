# Excel Agent
# This agent is responsible for generating Excel files.

import pandas as pd

def generate_excel(data, output_path):
    """
    Generate an Excel file based on the provided data.

    Args:
        data (dict): Data to be written to the Excel file.
        output_path (str): Path to save the generated Excel file.

    Returns:
        str: Path to the generated Excel file.
    """
    # Placeholder for Excel generation logic
    df = pd.DataFrame(data.get("rows", []), columns=data.get("columns", []))
    df.to_excel(output_path, index=False)
    return output_path