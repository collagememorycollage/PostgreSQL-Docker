#!/usr/bin/env python
# coding: utf-8

import pandas as pd 
from sqlalchemy import create_engine
from time import time
engine = create_engine('postgresql://root:root@localhost:5432/ny_taxi')

df = pd.read_csv('taxi_zone_lookup.csv')

pd.io.sql.get_schema(df, name='taxi_zone')

engine.connect()

df_iter = pd.read_csv('taxi_zone_lookup.csv', iterator=True, chunksize = 20)

df = next(df_iter)

df.head(n=0)

df.head(n=0).to_sql(name='taxi_zone', con=engine, if_exists='replace')


while True:
    t_start = time()

    df = next(df_iter)
    df.to_sql(name='taxi_zone', con=engine, if_exists='append')

    t_end = time()
    print('inserted another chunk, took %.3f seconds' %(t_end - t_start))
