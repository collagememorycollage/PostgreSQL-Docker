#!/usr/bin/env python
# coding: utf-8

import argparse
import os
import pandas as pd
from sqlalchemy import create_engine
from time import time

#df = pd.read_csv('taxi_zone_lookup.csv')

#pd.io.sql.get_schema(df, name='taxi_zone')

#engine.connect()

def main(params):

    user = params.user
    password = params.password
    host = params.host
    
    # Handle Docker networking - when running in container, localhost refers to container, not host
    if host == 'localhost':
        # On macOS/Windows Docker Desktop, use host.docker.internal
        # On Linux, use host.docker.internal or the host's IP
        host = 'host.docker.internal'
    
    port = params.port
    db = params.db
    table_name = params.table_name
    url = params.url

    csv_name = 'output.csv'

    #download the csv file
    os.system(f"wget {url} -O {csv_name}")

    print(f"Connecting to PostgreSQL at {host}:{port}")
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db}')
    
    # Test the connection before proceeding
    try:
        connection = engine.connect()
        print("Database connection successful!")
        connection.close()
    except Exception as e:
        print(f"Database connection failed: {e}")
        print(f"Attempted to connect to: postgresql://{user}:***@{host}:{port}/{db}")
        return

    df_iter = pd.read_csv(csv_name, iterator=True, chunksize = 20)

    df = next(df_iter)

#df.head(n=0)

    df.head(n=0).to_sql(name=table_name, con=engine, if_exists='replace')

    while True:
        try:
            t_start = time()

            df = next(df_iter)
            df.to_sql(name=table_name, con=engine, if_exists='append')

            t_end = time()
            print('inserted another chunk, took %.3f seconds' %(t_end - t_start))
        except StopIteration:
            print("Finished ingesting all data!")
            break
        except Exception as e:
            print(f"Error processing chunk: {e}")
            break




parser = argparse.ArgumentParser(description='Ingest CSV data to Postgres')

#user
#password
#host
#port
#database name
#table name
#url of the csv
if __name__ == '__main__':

    parser.add_argument('--user', help='username for postgres')
    parser.add_argument('--password', help='password for postgres')
    parser.add_argument('--host', help='host for poatgres')
    parser.add_argument('--port', type=int, help='port for postgres')
    parser.add_argument('--db', help='database name')
    parser.add_argument('--table_name', help="name of the table where we will result to")
    parser.add_argument('--url', help="url of the csv file")

    args = parser.parse_args()
#    print(args.accumulate(args.integers))
    main(args)


#df.head(n=0)





