from lxml import html
import re
from pprint import pprint


def parser(text):
    tree = html.fromstring(text)
    result = []
    for outlets in tree.xpath('//div[@class="panel panel-default custom-panel"]'):
        address= outlets.xpath('string(.//p[@class="grey-text mb-0"])').strip()
        city_match = re.search(r'([A-Z]+)\s+\d{6}', address)
        if city_match:
            city_match=city_match.group(1)
        else:
            city_match="MUMBAI"
        pincode=re.search(r'\b(\d{6})\b', address)
        if pincode:
            pincode=pincode.group(1)

        outlet_dict={
            "OutletName":outlets.xpath('string(.//div[@class="media-body"]//h2)').strip(),
            "area":outlets.xpath('string(.//p[@class="city-main-sub-title"])').strip(),
            "address":address,
            "city":city_match,
            "pincode":pincode,
            "DeliveryTime":outlets.xpath('string(.//p[contains(@class,"red-text")])').strip(),
            "Cost":outlets.xpath('string(.//div[contains(@class,"res-cost")]//span[2])'),
            "timing":outlets.xpath('string(.//div[contains(@class,"res-timing")]//div/text()[1])').strip(),
            "Status":outlets.xpath('string(.//div[contains(@class,"res-timing")]//div/span)').strip(),
            "goodFor":outlets.xpath('string(.//div[contains(@class,"clearfix")]//p)').strip(),
            "phone":outlets.xpath('string(.//div[contains(@class,"call")]//p[2])'),
            "StoreUrl":"https://www.dominos.co.in" + str(outlets.xpath('string(.//div[@class="media-body"]//a[1]/@href)').strip()),
            "menuUrl":outlets.xpath('string(.//a[contains(text(),"View Menu")]/@href)')
        }
        result.append(outlet_dict)

    return result
