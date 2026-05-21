import typer
from maps_scraper import run_pipeline
from db import init_db, get_leads
from tabulate import tabulate

app = typer.Typer()

# 🔥 SCRAPE COMMAND
@app.command()
def scrape(category: str, city: str, max_results: int = 100):
    query = f"{category} in {city}"
    run_pipeline(query , max_results)


# 🔥 SHOW COMMAND
@app.command()
def show(limit: int = 10):
    leads = get_leads(limit=limit)

    from tabulate import tabulate
    headers = ["Name", "Rating", "Reviews", "Phone", "Website", "Address", "Category", "City"]
    print(tabulate(leads, headers=headers, tablefmt="grid"))

@app.command()
def delete(url: str):
    """
    Delete a lead by URL
    """
    from db import delete_lead_by_url

    delete_lead_by_url(url)

@app.command()
def clear():
    """
    Delete ALL leads from database
    """
    from db import clear_all_leads

    confirm = input("⚠️ Are you sure you want to delete ALL leads? (y/n): ")

    if confirm.lower() == "y":
        clear_all_leads()
    else:
        print("❌ Cancelled")

if __name__ == "__main__":
    app()