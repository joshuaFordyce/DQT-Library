from trino.dbapi import TrinoConnection
from typing import Optional

def receive_query():
    """ Function to receive a query from the user """
    query = input("Please enter your SQL query: ")
    if not query.strip():
        print("No query provided.")
        return None
    return query

def trino_query_cost(conn: TrinoConnection, query: str) -> Optional[str]:
    """ Function to estimate the cost of a SQL query"""
    try:
        with conn.cursor() as cursor:
            if not query.strip():
                return "No query provided."
            cursor.execute(f"EXPLAIN (TYPE COSTS)", {query})
            cost_info = cursor.fetchone()
            if cost_info:
                columns = [[desc[0]] for desc in cursor.description]
                cost_dict = dict(zip(columns, cost_info))
                return ",".join([f"{key}: {value}" for key, value in cost_dict.items()])
            else:
                return "No cost information available for the query."
    except Exception as e:
        return "Error estimating query cost: " + str(e)
    return None

def spark_query_cost(spark_session, query: str) -> Optional[str]:
    """ Function to estimate the cost of a SQL query in Spark """
    try:
        query_plan = spark_session.sql(query).explain(extended=True)
        return f"Spark query plan: {query_plan}"
    except Exception as e:
        return "Error estimating Spark query cost: " + str(e)


def get_trino_cost(conn: TrinoConnection):
    """ Main function to get the query cost """
    query = receive_query()
    if not query:
        print("No query provided.")
        return
    cost = trino_query_cost(conn, query)
    if cost:
        print("Trino Query Cost: " + cost)
    else:
        print("Could not retrieve Trino query cost.")
    return

def get_spark_cost(spark_session):
    """ Main function to gt the Spark query cost """
    query = receive_query()
    if not query:
        print ("no query provided.")
        return
    cost = spark_query_cost(spark_session, query)
    if cost:
        print("Spark Query Cost: " + cost)
    else:
        print("Could not retrieve Spark query cost.")
    return


    
    
