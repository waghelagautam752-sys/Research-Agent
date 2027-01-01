from SRC.tools.tools import web_search,scrape_url

output = scrape_url.invoke({
    "url": "https://ismalicious.com/package/fastpi"
})

print(output)
