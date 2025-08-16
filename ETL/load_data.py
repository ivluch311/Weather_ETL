import psycopg2
import logging
from airflow.providers.postgres.hooks.postgres import PostgresHook

def connect_to_db():
    logging.info('Connecting...')
    try:
        conn = PostgresHook(postgres_conn_id='postgresql_db_connection', enable_log_db_messages = True).get_conn()
        logging.info(conn)
        return conn
    except psycopg2.Error as e:
        logging.info(f'Error: {e}')
        raise

def create_tables(conn):
    logging.info('Creating tables...')
    with conn.cursor() as cursor:
        cursor.execute('''
        CREATE SCHEMA IF NOT EXISTS DEV;
        CREATE TABLE IF NOT EXISTS DEV.CITIES (
            CITY_ID SERIAL PRIMARY KEY,
            CITY_NAME VARCHAR(100) UNIQUE NOT NULL,
            UTC_OFFSET FLOAT
        );
        ''')
        logging.info('dev.CITIES Created.')
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS DEV.WEATHER_DATA (
            ID SERIAL PRIMARY KEY,
            CITY_ID INTEGER REFERENCES DEV.CITIES(CITY_ID),
            TEMPERATURE FLOAT,
            WEATHER_DESCRIPTION TEXT,
            WIND_SPEED FLOAT,
            TIME TIMESTAMP,
            INSERTED_AT TIMESTAMP DEFAULT NOW(),
            UNIQUE(CITY_ID, TIME)
        );
        ''')
        logging.info('dev.WEATHER_DATA Created.')
    conn.commit()
    logging.info('Tables created.')

def insert_records(conn, data):
    logging.info('Inserting data...')
    with conn.cursor() as cursor:
        cursor.execute('''
        INSERT INTO DEV.CITIES (city_name, utc_offset)
        VALUES (%s, %s)
        ON CONFLICT (city_name) DO UPDATE
        SET utc_offset = EXCLUDED.utc_offset
        RETURNING city_id;
        ''', (data['city'], data['utc_offset']))

        city_id = cursor.fetchone()[0]

        cursor.execute('''
        INSERT INTO DEV.WEATHER_DATA (
            CITY_ID, TEMPERATURE, WEATHER_DESCRIPTION,
            WIND_SPEED, TIME, INSERTED_AT
        )
        VALUES (%s, %s, %s, %s, %s, NOW())
        ON CONFLICT (CITY_ID, TIME) DO NOTHING;
        ''', (
            city_id,
            data['temperature'],
            data['weather_description'],
            data['wind_speed'],
            data['localtime']
        ))
        logging.info('WEATHER_DATA Created.')
    conn.commit()
    logging.info('Data inserted.')

def load_data(ti):
    data = ti.xcom_pull(task_ids='transform_weather_data')
    try:
        conn = connect_to_db()
        create_tables(conn)
        insert_records(conn, data)
    except Exception as e:
        logging.error(f"Error in load_data: {e}")
        raise
    finally:
        if conn:
            conn.close()
            logging.info(conn)
            logging.info('Connection closed.')