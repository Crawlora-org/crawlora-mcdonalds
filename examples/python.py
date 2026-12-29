import os

from crawlora_mcdonalds import McDonaldsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with McDonaldsClient(api_key=api_key) as client:
    categories = client.categories()
    print('categories', categories)
    menu = client.menu(category='breakfast')
    print('menu', menu)
