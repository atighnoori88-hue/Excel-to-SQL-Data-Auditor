import pandas as pd


def create_messy_excel():
    # Simulating raw export data from a client's system with duplicates and formatting issues
    raw_records = {
        "Order_ID": (101, 102, 103, 102, 104, 105, 106, 107),
        "Client_ID": (1, 2, 1, 2, 3, 2, 1, 3),
        "Product": (
            "  Laptop Pro ",
            "Wireless Mouse",
            "Mechanical Keyboard",
            "Wireless Mouse",
            "Monitor 24in",
            "USB-C Hub",
            "Laptop Stand",
            None,
        ),
        "Quantity": (2, 5, 1, 5, 3, 4, 2, 5),
        "Unit_Price": (850.0, 25.0, 75.0, 25.0, 210.0, 40.0, 35.0, 50.0),
    }

    df = pd.DataFrame(raw_records)
    df.to_excel("raw_orders.xlsx", index=False)
    print("Sample file 'raw_orders.xlsx' created successfully.")


if __name__ == "__main__":
    create_messy_excel()