def fetch_sales():
    print("Fetching sales data.........")

def filter_valid_sales():
    print("filtering valid sales data.........")

def summarize_data():
    print("summarizing sales data.........")


def gen_rep():
    fetch_sales()
    filter_valid_sales()
    summarize_data()

    print(f"Report is ready!")

gen_rep()
