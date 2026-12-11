import re
from xml.etree import ElementTree

import requests

XKCD_RSS = "https://xkcd.com/rss.xml"


def fetch_latest():
    resp = requests.get(XKCD_RSS)
    resp.raise_for_status()
    root = ElementTree.fromstring(resp.text)
    for item in root.findall("./channel/item"):
        link = item.findtext("link")
        m = re.fullmatch(r"https://xkcd\.com/(\d+)/?", link)
        if m:
            img_url = re.search(r'src="([^"]+)"', item.findtext("description")).group(1)
            return m.group(1), img_url
    raise ValueError("No comic found in feed")

def get_img(url):
    return requests.get(url).content
