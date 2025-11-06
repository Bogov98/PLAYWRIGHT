from playwright.sync_api import sync_playwright
import csv

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=300)
        context = browser.new_context(
            viewport=None  
        )
        page = context.new_page()
        page.evaluate("() => window.moveTo(0, 0); window.resizeTo(screen.width, screen.height);")  

       
        page.goto("https://www.scrapethissite.com/", timeout=30000)
        page.wait_for_timeout(2000)
        page.click("text=Sandbox")
        page.wait_for_timeout(2000)
        page.click("text=Countries of the World: A Simple Example")
        page.wait_for_timeout(2000)

       
        page.wait_for_selector(".country")
        countries = page.query_selector_all(".country")
        data = []

        for country in countries:
            name = country.query_selector(".country-name").inner_text().strip()
            capital = country.query_selector(".country-capital").inner_text().strip()
            population = country.query_selector(".country-population").inner_text().strip()
            area = country.query_selector(".country-area").inner_text().strip()
            data.append({
                "Country": name,
                "Capital": capital,
                "Population": population,
                "Area": area
            })

        with open("countries.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Country", "Capital", "Population", "Area"])
            writer.writeheader()
            writer.writerows(data)

        print(f"Se extrajeron {len(data)} países y se guardaron en countries.csv")
        page.wait_for_timeout(4000)
        browser.close()

if __name__ == "__main__":
    main()
