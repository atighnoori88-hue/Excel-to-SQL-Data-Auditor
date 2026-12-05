import os
import sqlite3
import pandas as pd


def clean_excel_data(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input file not found: {file_path}")

    df = pd.read_excel(file_path)

    # Remove rows with missing critical values
    df = df.dropna(subset=["Product", "Quantity", "Unit_Price"]).copy()

    # Strip extra spaces from text columns
    df["Product"] = df["Product"].astype(str).str.strip()

    # Drop exact duplicate order records
    df = df.drop_duplicates(subset=["Order_ID"])

    # Calculate total revenue per order
    df["Total_Amount"] = df["Quantity"] * df["Unit_Price"]
    return df


def setup_database(db_name, orders_df):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS orders")
    cursor.execute("DROP TABLE IF EXISTS clients")

    cursor.execute(
        """
        CREATE TABLE clients (
            client_id INTEGER PRIMARY KEY,
            client_name TEXT NOT NULL,
            country TEXT NOT NULL
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            client_id INTEGER,
            product TEXT,
            quantity INTEGER,
            unit_price REAL,
            total_amount REAL,
            FOREIGN KEY (client_id) REFERENCES clients (client_id)
        )
        """
    )

    clients_data = [
        (1, "NorthStar Tech", "USA"),
        (2, "Brighton Retail", "UK"),
        (3, "Maple Leaf Supply", "Canada"),
    ]
    cursor.executemany(
        "INSERT INTO clients (client_id, client_name, country) VALUES (?, ?, ?)",
        clients_data,
    )

    for _, row in orders_df.iterrows():
        cursor.execute(
            """
            INSERT INTO orders (order_id, client_id, product, quantity, unit_price, total_amount)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                int(row["Order_ID"]),
                int(row["Client_ID"]),
                row["Product"],
                int(row["Quantity"]),
                float(row["Unit_Price"]),
                float(row["Total_Amount"]),
            ),
        )

    conn.commit()
    return conn


def generate_audit_report(conn, output_excel):
    query = """
        SELECT 
            clients.client_name AS Client,
            clients.country AS Country,
            COUNT(orders.order_id) AS Total_Orders,
            SUM(orders.quantity) AS Items_Purchased,
            SUM(orders.total_amount) AS Total_Revenue
        FROM orders
        INNER JOIN clients ON orders.client_id = clients.client_id
        GROUP BY clients.client_name, clients.country
        ORDER BY Total_Revenue DESC
    """
    summary_df = pd.read_sql_query(query, conn)
    summary_df.to_excel(output_excel, index=False)
    print(f"Audit complete. Summary saved to '{output_excel}'.")
    print("\n--- Revenue Summary by Client ---")
    print(summary_df.to_string(index=False))


def main():
    input_file = "raw_orders.xlsx"
    db_file = "sales_audit.db"
    report_file = "clean_summary_report.xlsx"

    try:
        cleaned_df = clean_excel_data(input_file)
        connection = setup_database(db_file, cleaned_df)
        generate_audit_report(connection, report_file)
        connection.close()
    except Exception as error:
        print(f"Pipeline error: {error}")


if __name__ == "__main__":
    main()