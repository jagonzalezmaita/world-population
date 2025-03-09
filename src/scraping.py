import requests
from bs4 import BeautifulSoup
import pandas as pd

def get_population_data():
    
    url_population = 'https://www.worldometers.info/world-population/population-by-country/'    
    # Define columns to rename
    columns_rename = {'#': 'Rank', 'Country (or dependency)': 'Country'}    
    # Fetch the table data from the URL using the generic function
    population_data = fetch_table_data(url_population, columns_rename=columns_rename)
        
    return population_data


def get_geographic_coordinates():
    url_geographic_coordinates = "https://gist.github.com/ofou/df09a6834a8421b4f376c875194915c9#file-country-capital-lat-long-population-csv"
    # Define columns to rename and drop
    columns_rename = {'Capital City': 'Capital'}
    columns_drop = ['','Population', 'Capital Type']
    # Fetch the table data from the URL using the generic function
    geographic_coordinates_data = fetch_table_data(url_geographic_coordinates, columns_rename=columns_rename, columns_drop=columns_drop)
        
    return geographic_coordinates_data


def fetch_table_data(url, headers=None, timeout=10, columns_rename=None, columns_drop=None):
    # If headers are not provided, set a default user-agent header to simulate a browser request
    if headers is None:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    # We use get to download the contents of the webpage and store in a variable page
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        if response.status_code == 200 :
            page = response.text
        else:
            print(f"Error: The request to the URL returned a status code {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error in request: {e}")
    
    try:
        # create a soup object using the variable 'page'
        soup_page = BeautifulSoup(page,"html.parser")
        
        # find a html table in the web page. In html table is represented by the tag <table>
        tables = soup_page.find_all ('table')
        #verify that at least one table exists
        if (len(tables)>0):
            # We get the information of first table.
            table = soup_page.find_all ('table')[0]
            
            # We get the titles and clean titles
            #table_titles = [title.text.strip() for title in table.find_all ('th')]
            table_titles = [title.text.strip() for title in table.find("thead").find("tr").find_all(["th","td"])]
            
            # We create a dataframe with pandas
            data = pd.DataFrame(columns=table_titles)
            
            # We load the data, row by row
            for row in table.tbody.find_all("tr"):
                cols = row.find_all("td")
                if (cols != []):                    
                    data.loc[len(data)] = {data.columns[i]: cols[i].text.strip() for i in range(len(cols))}
            
            # Optionally rename columns if a dictionary is provided
            if columns_rename:
                data = data.rename(columns=columns_rename)
            
            # Optionally drop columns if a list is provided
            if columns_drop:
                data = data.drop(columns=columns_drop, axis=1)
                
            return data
        else:
            print("No tables found on the page.")
            return None
    
    except Exception as e:
        print(f"An error occurred: {e}")
        return None 