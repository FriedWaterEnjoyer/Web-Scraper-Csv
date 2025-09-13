#//// Imports ////#


from bs4 import BeautifulSoup
import requests
import csv


#//// Constant ////#


URLS = [

    "https://www.geeksforgeeks.org/python/implementing-web-scraping-python-beautiful-soup/",

    "https://www.audible.com/search?keywords=book&node=18573211011",

]


#//// Requests Shenanigans ////#


#//// Geeks For Geeks Request ////#


filename_geeks = "geeksforgeeks_data.csv" # Creating a filename, to which the data will be stored later on.


all_text_geeks = ""

da_response = requests.get(URLS[0]) # Getting hold of the first URL in the list

da_soup = BeautifulSoup(da_response.content, "html.parser")


#---- Getting hold of all the paragraphs ----#


da_text_list = da_soup.find_all(name="p") # Getting hold of all the <p> elements on the webpage.

for da_p in da_text_list: # Looping through the list in order to get the hold of each element.
    all_text_geeks += da_p.getText() # Getting the text without any of the HTML tags, storing it into a variable.


#---- Getting hold of all the anchor tags ----#


all_links = [] # Making an empty list, to which I'll append all the links on the website later on.

da_anchor_list = da_soup.find_all(name="a")

for da_a in da_anchor_list:

    da_link = da_a.get("href")

    if da_link[0] != "#": # Preprocessing the links. (In other words, if a link starts with "#", then don't add it to the list).

        all_links.append(da_link)


geeks_data = [ # Storing all the fetched data into a variable.

    ["Text", "Links"],

    [all_text_geeks, all_links],

]

with open(filename_geeks, "w", newline="") as da_geeks_file: # Creating a new file with "w" mode.

    da_writer = csv.writer(da_geeks_file, delimiter="|") # Declaring a writer, setting a delimiter as "|".

    da_writer.writerows(geeks_data) # Passing the data variable into the writer.


#//// Amazon Request ////#


filename_amazon = "amazon_imgs.csv"

all_imgs_links = []

da_response = requests.get(URLS[1])

da_soup = BeautifulSoup(da_response.content, "html.parser")

all_imgs = da_soup.find_all(name="img")

for da_img in all_imgs:

    all_imgs_links.append(da_img.get("src"))


data_amazon = [

    ["Links"],

    [all_imgs_links],

]

with open(filename_amazon, "w", newline="") as da_amazon_file:

    da_writer = csv.writer(da_amazon_file, delimiter="|")

    da_writer.writerows(data_amazon)
