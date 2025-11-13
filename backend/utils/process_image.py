import pandas as pd

def extract_table_data(image_bytes):
    """
    Mock function: Replace with your real image-to-table logic.
    For now, we’ll just return a sample pandas DataFrame.
    """

    # Example: pretend you extracted data from an image
    data = [
        {"Item": "Apple", "Quantity": 3, "Price": 0.99},
        {"Item": "Banana", "Quantity": 6, "Price": 0.59},
        {"Item": "Orange", "Quantity": 2, "Price": 0.79},
    ]

    df = pd.DataFrame(data)
    return df