# Elwyn Chow 2025-08-31
import requests, bs4
import numpy as np

# Calculates the maximum x and y coordinates in the Google Doc
# ie the grid dimensions.
def get_maximum_gridsize(soup):
    # coordinates for each axis.
    x_values = []
    y_values = []
    
    tr_list = soup.select("table tr")
    
    for tr in tr_list[1:]: # Loop through alll table rows except header row
        td = tr.select("td")
        
        # Extract and store x and y coordinates as integers
        x_values.append(int((td[0].select("span"))[0].text))
        y_values.append(int((td[2].select("span"))[0].text))
    
    # Returns maximum values
    return max(x_values), max(y_values)
    
# The main function. Fetches and parses Google Doc then returns 2D array, maximum x and y values
def parse_google_doc(url):
    res = requests.get(url)
    res.raise_for_status()
    soup = bs4.BeautifulSoup(res.text, 'html.parser')

    maximum_x, maximum_y = get_maximum_gridsize(soup)
    
    # Create 2D array. Add 1 to maximum_x and maximum_y because the grid is 0-indexed.
    empty_array = [[" "]*(maximum_x+1)]*(maximum_y+1)
    characters_2d = np.array(empty_array)
    
    tr_list = soup.select("table tr")
    
    for tr in tr_list[1:]: # Loop through each table row but skip header row
        td = tr.select("td")
    
        # Extract data
        x_coord = int((td[0].select("span"))[0].text)
        unicode_char = (td[1].select("span"))[0].text
        y_coord = int((td[2].select("span"))[0].text)
        
        # Store char in 2D array
        characters_2d[y_coord][x_coord] = unicode_char
       
    return characters_2d, maximum_x, maximum_y
   
# Displays data from parsed Google Doc file 
def display_2d(characters_2d, maximum_x, maximum_y):
    # Empty lines. I am using onlinegdb.com/online_python_compiler and it's got a white toolbar
    print("\n" * 3)

    for y in range(maximum_y, -1, -1):
        for x in range(maximum_x + 1):
            print(characters_2d[y][x], end='')
        print("")
            
            

# Sample URL produces "F"
sample_url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"

# Harder URL produces "KICWED8" or WICKED8?
harder_url = "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"

characters_2d, maximum_x, maximum_y = parse_google_doc(harder_url)
display_2d(characters_2d, maximum_x, maximum_y)

