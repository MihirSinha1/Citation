import mysql.connector
import pandas as pd
# Replace these with your actual MySQL Workbench credentials
conn = mysql.connector.connect(
    host='127.0.0.1',        # or your server IP
    user='root',    # MySQL username
    password='',# MySQL password
    database='220816_1660648339' # Name of the database
)


def get_curated_login_user_data(conn):
  
    # Step 2: Define the query
    query = """
    SELECT 
        id,
        email,
        name,
        rating_for_current_year,
        rating_for_last_year,
        rating_for_2nd_last_year,
        rating_for_3rd_last_year,
        rating_for_4th_last_year,
        rating_for_5th_last_year,
        designation_name
    FROM login_user
    """

    # Step 3: Load data into DataFrame
    # df = pd.read_sql(query, conn)
    df=pd.read_csv("login_user_sample.csv")

    # Step 4: Close connection
    conn.close()

    return df

