# 🎬 Movie Explorer

Console-based Python application for searching movies using a hybrid database architecture (**MySQL + MongoDB**).

---

## 📌 Project Overview

**Movie Explorer** is a command-line application that allows users to search movies in the **Sakila database** and analyze search activity.

The project demonstrates:

* Working with relational databases (**MySQL**)
* Using NoSQL databases (**MongoDB**) for logging and analytics
* User-friendly CLI interface with input validation

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file based on `.env_example`:

```
MYSQL_HOST=your_host
MYSQL_PORT=3306
MYSQL_USER=your_user
MYSQL_PASSWORD=your_password
MYSQL_DB=sakila

MONGO_URI=your_mongo_uri
MONGO_DB=your_database
MONGO_COLLECTION=your_collection
```

### 3. Run the application

```
python main.py
```

## 📊 Example Output

```
🎬 Movie Explorer Menu
==================================================
1. Search movies by keyword
2. Search movies by category and year range
3. View search statistics
0. Exit
==================================================
```

---
## 📁 Project Structure

```
Movie_explorer/
│
├── database/
│   ├── mysql_connector.py
│   ├── mongo_connector.py
│   └── db_output_messages.py
│
├── services/
│   ├── movie_search.py
│   ├── search_logs.py
│   └── statistics_service.py
│
├── user_interface/
│   ├── formatter.py
│   ├── search_handlers.py
│   ├── main_menu.py
│   ├── statistics_menu.py
│   └── user_input.py
│
├── main.py
├── requirements.txt
├── .env
├── .env_example
├── .gitignore
└── README.md
```

---

## 🚀 Features

### 🔍 Movie Search

* Search movies by **keyword** (case-insensitive, partial match)
* Search by **category + year range**
* Pagination using `LIMIT` / `OFFSET`
* Page navigation (`Page X of Y`)

### 📊 Search Analytics

* View **Top 5 most popular queries**
* View **Last 5 unique queries**
* Track:

  * search parameters
  * timestamp
  * number of times each query was used

### 🛡 Input Handling

* Validation for all user inputs
* Protection against invalid values
* Safe handling of database errors

---

## 🏗 Project Architecture

The project follows a **layered architecture**:

### 1. Database Layer (`database/`)

* Handles connections to MySQL and MongoDB
* Contains reusable database-related messages
* Executes queries safely with error handling

### 2. Service Layer (`services/`)

* Handles searching, logging, and statistics
* Independent from UI

### 3. UI Layer (`user_interface/`)

* Handles user interaction
* Input validation and menus
* Output formatting

---

## 🧰 Technologies Used

* **Python 3**
* **MySQL (Sakila database)** — main data source
* **MongoDB** — logging and analytics
* **PyMySQL** — MySQL connector
* **PyMongo** — MongoDB driver
* **python-dotenv** — environment configuration

---


## 🎯 Key Design Decisions

* **Case normalization** for search keywords to avoid duplicate logs
* Separation of concerns (UI ≠ Services ≠ Database)
* Graceful error handling (application never crashes)
* Pagination implemented using `LIMIT/OFFSET` for simplicity

---

## 👩‍💻 Author

**Alina Rytska**
Python Developer Student

---

## 📌 Notes

* `.env` file is excluded from the repository
* The project is designed for educational purposes
* Uses the **Sakila sample database**
