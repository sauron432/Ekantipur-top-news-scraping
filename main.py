from playwright.sync_api import sync_playwright
import json

def entertainment_news():
    with sync_playwright() as p:
        entertainment = []
        base_url = "https://ekantipur.com/"
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(base_url)
        page.locator("a:has-text('मनोरञ्जन')").first.click()
        page.wait_for_selector(".category-inner-wrapper")
        # Scroll down to trigger lazy loading
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        # wait for images to load
        page.wait_for_timeout(2000)  
        articles = page.locator(".category-inner-wrapper").all()
        for article in articles[:5]:
            title = article.locator("h2 a").text_content().strip()
            author = article.locator(".author-name p a")
            author_name = author.text_content().strip() if author.count() >  0 else None
            img = article.locator(".category-image img")
            img_url = img.get_attribute("src") if img.count() > 0 else None
            # print(title)
            # print(author_name)
            # print(img_url)
            entertainment.append({
                'title':title,
                'image_url':img_url,
                'category':'मनोरञ्जन',
                'author':author_name
            })        
        browser.close()
        return entertainment

def cartoon():
    with sync_playwright() as p:
        base_url = "https://ekantipur.com/"
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(base_url)
        page.click("a[href*='cartoon']")
        page.wait_for_load_state("networkidle")
        # Scroll down to trigger lazy loading
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        # wait for images to load
        page.wait_for_timeout(2000)
        cartoons = []
        items = page.locator(".cartoon-wrapper").all()
        for item in items[:5]:
            description = item.locator(".cartoon-description")
            title = description.text_content().strip() if description.count()>0 else None
            img = item.locator(".cartoon-image figure img")
            if img.count() > 0:
                image_url = img.get_attribute("src") or None
            else:
                image_url = None
            cartoons.append({
                "title":title,
                "image_url":image_url,
                "category":"कार्टुन"
            })
        browser.close()
        return cartoons

def main():
    output = {
        "entertainment_news": entertainment_news(),
        "cartoons": cartoon()
    }

    with open("output.json", "w", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=2)

    print("File saved!")


if __name__ == "__main__":
    main()