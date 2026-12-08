from pathlib import Path

from openpyxl import Workbook


def main():
    # Create a workbook
    wb = Workbook()

    # Select the active worksheet
    ws = wb.active
    assert ws is not None
    ws.title = "Inventory"

    # Add some data
    ws["A1"] = "Part Number"
    ws["B1"] = "Quantity"

    ws["A2"] = "ABC-123"
    ws["B2"] = 100

    ws["A3"] = "XYZ-456"
    ws["B3"] = 250

    # Save next to this script instead of relying on the current directory
    output_path = Path(__file__).resolve().parent / "Inventory.xlsx"
    wb.save(output_path)

    print(f"Workbook created successfully: {output_path}")


if __name__ == "__main__":
    main()
