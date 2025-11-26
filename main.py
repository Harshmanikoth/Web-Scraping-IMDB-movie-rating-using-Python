# from bs4 import BeautifulSoup
# import requests
# import re
# import pandas as pd
# # Downloading imdb top 250 movie's data
# url = 'https://www.imdb.com/chart/top/'
# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")
# movies = soup.select('td.titleColumn')
# crew = [a.attrs.get('title') for a in soup.select('td.titleColumn a')]
# ratings = [b.attrs.get('data-value')
#         for b in soup.select('td.posterColumn span[name=ir]')]
# # create a empty list for storing
# # movie information
# list = []

# # Iterating over movies to extract
# # each movie's details
# for index in range(0, len(movies)):
    
#     # Separating movie into: 'place',
#     # 'title', 'year'
#     movie_string = movies[index].get_text()
#     movie = (' '.join(movie_string.split()).replace('.', ''))
#     movie_title = movie[len(str(index))+1:-7]
#     year = re.search('\((.*?)\)', movie_string).group(1)
#     place = movie[:len(str(index))-(len(movie))]
#     data = {"place": place,
#             "movie_title": movie_title,
#             "rating": ratings[index],
#             "year": year,
#             "star_cast": crew[index],
#             }
#     list.append(data)
# print(len(movies))

# for movie in list:
#     print(movie['place'], '-', movie['movie_title'], '('+movie['year'] +
#           ') -', 'Starring:', movie['star_cast'], movie['rating'])
# #saving the list as dataframe
# #then converting into .csv file
# df = pd.DataFrame(list)
# df.to_csv('imdb_top_250_movies.csv',index=False)
from bs4 import BeautifulSoup
import requests
import re
import pandas as pd

# Step 1: Send request with headers to avoid IMDb blocking
url = "https://www.imdb.com/chart/top/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(url, headers=headers)

# Step 2: Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Step 3: IMDb now uses 'tbody' with class 'ipc-metadata-list'
movies = soup.select("li.ipc-metadata-list-summary-item")
print("Number of movies found:", len(movies))  # should show 250

# Step 4: Extract movie data
data_list = []
for index, movie in enumerate(movies, start=1):
    title_tag = movie.select_one("h3")
    title = title_tag.get_text(strip=True) if title_tag else "N/A"

    year_tag = movie.select_one("span.ipc-title__secondary-text")
    year = year_tag.get_text(strip=True) if year_tag else "N/A"

    rating_tag = movie.select_one("span.ipc-rating-star")
    rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

    crew_tag = movie.select_one("div.sc-14dd939d-7")
    crew = crew_tag.get_text(strip=True) if crew_tag else "N/A"

    data_list.append({
        "place": index,
        "movie_title": title,
        "year": year,
        "rating": rating,
        "star_cast": crew
    })

# Step 5: Print first few for confirmation
for m in data_list[:]:
    print(f"{m['place']} - {m['movie_title']} ({m['year']}) - Rating: {m['rating']} - Cast: {m['star_cast']}")

# Step 6: Save to CSV
df = pd.DataFrame(data_list)
df.to_csv("imdb_top_250_movies.csv", index=False)
print("\n✅ Data saved as 'imdb_top_250_movies.csv'")



