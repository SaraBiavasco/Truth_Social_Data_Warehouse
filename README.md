# Truth Social Data Warehouse: from raw posts to OLAP cube and dashboards

End-to-end Business Intelligence project on about **930,000 Truth Social posts** and their event streams (posts, likes, reposts, replies). The pipeline goes from data cleaning and NLP topic modelling in Python to a **star-schema data warehouse on SQL Server**, ETL with **SSIS**, a multidimensional **SSAS cube** queried with **MDX**, and **Power BI** dashboards.

University project for *Laboratory of Data Science* (Decision Support Systems, Module II), MSc in Data Science and Business Informatics, University of Pisa, A.Y. 2026/2027. Group project.

## Highlights

- **Data cleaning and integration** of 7 heterogeneous sources (CSV, XML, JSON, ARFF): duplicate posts and users, posts whose IDs pointed to other posts, reposts that duplicated the likes of the original, missing authors recovered from post URLs, creation times rebuilt from Snowflake IDs, time zones converted to US Eastern Time.
- **Post categorization with BERTopic**: sentence embeddings, UMAP and HDBSCAN on a 50k-post sample, outlier reduction and c-TF-IDF assignment of every post to one of **28 interpretable topics** (e.g. Covid and vaccines, Russia/Ukraine war, Border and immigration, 2020 election).
- **Star-schema data warehouse** on SQL Server, with events as facts and users, posts and dates as dimensions. The warehouse was loaded twice: with a plain-Python loader (`pyodbc`, batched inserts) and with SSIS.
- **SSIS ETL and analytics**: loading the full event table from the server, then night/day activity scores, monthly likes by category, trending and flopping posts per user and category, and custom queries on high-follower accounts and hashtags, built mostly with native SSIS components rather than SQL.
- **OLAP cube (SSAS)** with date hierarchies and measures for events, likes, posts and media size, queried with **MDX**: monthly events per account, yearly media storage estimate, year-over-year change by category, seasonal likes against the previous year, and detection of like spikes against a 3-month moving average.
- **Power BI dashboards** connected live to the cube: the reaction to Biden's withdrawal from the 2024 race and Donald Trump's activity in 2022.

## Data warehouse schema

```mermaid
erDiagram
    EVENTS }o--|| USERS : "UserId (actor)"
    EVENTS }o--|| USERS : "AuthorId (post author)"
    EVENTS }o--|| TRUTHS : TruthId
    EVENTS }o--|| EVENTDATES : DateId
    EVENTS {
        int EventId PK
        int UserId FK
        int AuthorId FK
        bigint TruthId FK
        int DateId FK
        time EventDateTimeET
        varchar EventType "e.g. CR = post created, LI = like"
        nvarchar Hashtag
        float MediaSizeMB
    }
    USERS {
        int UserId PK
        nvarchar Username
        int FollowerCount
    }
    TRUTHS {
        bigint TruthId PK
        bit IsRetruth
        bit IsReply
        bigint OriginalTruth
        bigint TruthRetruthed
        nvarchar Category
    }
    EVENTDATES {
        int DateId PK
        int MonthId
        tinyint EventDay
        tinyint EventMonth
        nvarchar EventSeason
        smallint EventYear
    }
```

`Users` plays two roles: the account that performs the event and the author of the post.

## Repository structure

```
notebooks/
  01_data_preparation.ipynb             cleaning and integration of all sources
  02_post_categorization_bertopic.ipynb topic modelling and post categories
sql/
  03_create_dw_schema.sql               star schema (Python and SSIS copies)
src/
  04_split_tables.py                    one CSV per warehouse table (standard library only)
  05_load_dw_python.py                  loads the warehouse with pyodbc
  06_download_events.py                 downloads a sample of the event table
ssis/                                   SSIS projects, assignments 7-13
olap_cube/                              SSAS multidimensional project (cube, dimensions, DSV)
mdx/                                    MDX queries on the cube
dashboards/                             Power BI reports (.pbix, live connection to the cube) and screenshots
results/                                outputs of the SSIS queries
docs/                                   project report and guidelines
```

## Tech stack

Python (pandas, scikit-learn, BERTopic, UMAP, PyTorch, pyodbc) · SQL Server · T-SQL · SSIS · SSAS · MDX · Power BI

## How to run

The raw data were provided by the course and are not included. The original corpus comes from the Truth Social dataset by [Gerard et al. (2023)](https://arxiv.org/abs/2303.11240), integrated with [TruthSocial_2024ElectionInitiative](https://github.com/kashish-s/TruthSocial_2024ElectionInitiative). The full event table and the database ran on the course SQL Server.

1. Put the raw files (`truths.csv`, `users.xml`, `follows.json`, `hashtags.json`, `media.json`, `external_urls.json`, `quotes.json`, `subsample_events.xml`, `additional_truths.arff`) in `data/raw/`.
2. Install the dependencies: `pip install -r requirements.txt`.
3. Run `notebooks/01_data_preparation.ipynb`, then `notebooks/02_post_categorization_bertopic.ipynb`. Both write to `data/interim/`.
4. Run `python src/04_split_tables.py`, which writes the warehouse tables to `data/processed/`.
5. Create the schema with `sql/03_create_dw_schema.sql`, set the connection in environment variables (see `.env.example`) and run `python src/05_load_dw_python.py`.
6. Open the SSIS and SSAS projects in Visual Studio with the SQL Server Integration Services and Analysis Services extensions. The connection managers point to `C:\truth-social-data-warehouse\` and to the course server, so update them to your paths and server.

## Notes

Code comments are in Italian. Assignment 1 and 2 could use any library; from assignment 4 on, the course required plain Python without pandas-like packages.
