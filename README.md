# 🎬 IMDb Top 250 Movies Scraper

This project scrapes the latest **IMDb Top 250 Movies** list using Python.  
It extracts movie details such as:

- ⭐ Rank  
- 🎥 Movie Title  
- 📅 Release Year  
- 🌟 IMDb Rating  
- 👨‍🎤 Star Cast  

The extracted data is saved in a structured CSV file named **`imdb_top_250_movies.csv`**.

---

## 📌 **Project Features**
- Works with IMDb’s latest website layout  
- Uses BeautifulSoup for fast & accurate scraping  
- Automatically assigns ranking  
- Exports data to an easy-to-use CSV file  
- Clean Python code with modern selectors  

---

## 🛠️ **Technologies Used**
| Library | Purpose |
|--------|---------|
| **requests** | Fetching IMDb webpage |
| **BeautifulSoup4** | HTML parsing |
| **re** | Extracting text patterns |
| **pandas** | Exporting data to CSV |

---

## ▶️ **How to Run This Project**

### **1️⃣ Install dependencies**
```bash
pip install requests beautifulsoup4 pandas
```

### **2️⃣ Run the script**
```bash
python main.py
```

### **3️⃣ Output**
After running, a file will be created:

```
imdb_top_250_movies.csv
```

This file will contain all 250 movies with ranking, title, year, rating, and cast.

---

## 📂 **Project Structure**
```
project/
│── main.py
│── imdb_top_250_movies.csv   # auto-generated
│── README.md
```

---

## 📄 **Code Overview**
Your script performs:

1. Sending request to IMDb with headers  
2. Parsing updated IMDb HTML layout  
3. Scraping movie details from list items  
4. Storing everything into a dictionary list  
5. Exporting as CSV  

---

## 🚀 **Future Enhancements**
Optional improvements you can add:

- Save data to SQL database  
- Build a Streamlit dashboard  
- Scrape genres, runtime, and directors  
- Auto-refresh daily using cron  

---

## 📄 License
This project is open-source and free to use.

---

## 🙌 Author
Created by **Harsh Manikoth**

