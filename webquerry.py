#Goal: Dowload some FDA recall data from the web. We can use regular expressions to process
#the XML and print out the products
#Product #
#Brand, Company, Date
import re
import os.path
import urllib.request as web

url = "https://www.fda.gov/media/191968/download?attachment"

if (not os.path.isfile("fda_recalls.xml")):
    webpage = web.urlopen(url)
    xml_data = webpage.read()

    fd = open("fda_recalls.xml", "wb")
    fd.write(xml_data)
    fd.close()

xml_file = open("fda_recalls.xml", "r")

line = ""

#skip any header information in the XML file
while line != "<recallsdata>":
    line = xml_file.readline().strip()

product_num = 1

while line != "</recallsdata>":

    print(f"Product {product_num}: ")

    while(line != "</recalls>"):

        line = xml_file.readline().strip()
        matches = re.search(r"<(\w+)>(.*?)</\1>", line)

        if matches != None and matches.group(1) in ["Brand", "Company", "Date"]:
            print(f"\t {matches.group(1)}: {matches.group(2).replace("&amp;", "&")}")

    product_num += 1

    line = xml_file.readline().strip()

xml_file.close()


