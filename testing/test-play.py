# test_fetch_page.py

from tools import fetch_page  # <-- this imports your function

def test():
    # CHANGE THIS: use any JS-rendered or normal page
    url = "https://tds-llm-analysis.s-anand.net/demo-audio?email=23f3003494%40ds.study.iitm.ac.in&id=4172"

    print(f"Fetching page: {url}\n")

    try:
        result = fetch_page(url)
    except Exception as e:
        print("ERROR OCCURRED:", e)
        return

    print("\n=== FINAL URL ===")
    print(result["final_url"])

    print("\n=== ASSET URLS ===")
    for asset in result["asset_urls"]:
        print(" -", asset)

    print("\n=== EXTRACTED TEXT (first 500 chars) ===")
    text = result["visible_text"]
    print(text[:500])

    print("\n=== RAW HTML LENGTH ===")
    print(len(result["html"]))


if __name__ == "__main__":
    test()
