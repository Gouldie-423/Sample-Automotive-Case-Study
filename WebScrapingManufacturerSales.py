!pip3 install html5lib

import pandas as pd
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import ntpath

def scrape_links(base_url): #scraping homepage to identify all brands and their corresponding hyperlinks
    response = requests.get(base_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    links = []
    
    for a in soup.find_all("a", href=True): #looking for all href tags (represeting url's)
        href = a["href"]
    
        # keep only links that contain the segment you care about
        if "us-market-brand/" in href:
            full_url = urljoin(base_url, href)
            links.append(full_url)
    return links

def scrape_tables(links):
    output = []
    for link in list(set(links)): #iterating through unique links in list (occasionally duplicates)
        make_name = ntpath.basename(link) #using ntpath.basename to pull name of brand from end of url
        # Read all tables on the page (returns a list of DataFrames)
        tables = pd.read_html(link) #using pandas to grab the tables and convert them to dataframes immediatley
        
        # Pass over tables with more columns (quarterly reports) in favor of yearly reports
        for df in tables:
            if len(df.columns)>2:
                pass
            else:
                df['Make'] = make_name.upper()
                df = df[df['Year']!='Total'] #removing record containing yearly totals. Prevents column from being int & can be calculated later
                output.append(df)
    return pd.concat(output,axis=0,ignore_index=True) #ignoring index to prevent random unnamed columns


# Example: main page you want to scrape
base_url = "https://carfigures.com/us-market-brand"

links = scrape_links(base_url)
df = scrape_tables(links)


df.to_csv('BrandSalesData.csv')