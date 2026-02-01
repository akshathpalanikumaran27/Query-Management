
import csv
import sqlite3
import os

def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(e)

    return conn

def create_table(conn, create_table_sql):

    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except sqlite3.Error as e:
        print(e)

def main():
    database = "car_sales.db"
    if os.path.exists(database):
        os.remove(database)

    sql_create_manufacturers_table = """ CREATE TABLE IF NOT EXISTS Manufacturers (
                                        manufacturer_id integer PRIMARY KEY,
                                        name text NOT NULL UNIQUE
                                    ); """

    sql_create_models_table = """CREATE TABLE IF NOT EXISTS Models (
                                    model_id integer PRIMARY KEY,
                                    name text NOT NULL,
                                    manufacturer_id integer NOT NULL,
                                    FOREIGN KEY (manufacturer_id) REFERENCES Manufacturers (manufacturer_id),
                                    UNIQUE(name, manufacturer_id)
                                );"""

    sql_create_cars_table = """CREATE TABLE IF NOT EXISTS Cars (
                                car_id integer PRIMARY KEY AUTOINCREMENT,
                                model_id integer NOT NULL,
                                engine_size text,
                                fuel_type text,
                                year_of_manufacture integer,
                                mileage integer,
                                FOREIGN KEY (model_id) REFERENCES Models (model_id)
                            );"""
    
    sql_create_sales_table = """CREATE TABLE IF NOT EXISTS Sales (
                                sale_id integer PRIMARY KEY AUTOINCREMENT,
                                car_id integer NOT NULL,
                                price integer,
                                FOREIGN KEY (car_id) REFERENCES Cars (car_id)
                            );"""

    conn = create_connection(database)

    if conn is not None:
        create_table(conn, sql_create_manufacturers_table)
        create_table(conn, sql_create_models_table)
        create_table(conn, sql_create_cars_table)
        create_table(conn, sql_create_sales_table)
    else:
        print("Error! cannot create the database connection.")
        return
    
    cur = conn.cursor()

    with open('car_sales_data.csv', 'r', encoding='utf-8') as fin:
        dr = csv.DictReader(fin)
        
        manufacturers = {}
        models = {}

        for row in dr:
            manufacturer_name = row['manufacturer']
            model_name = row['model']
            
            if manufacturer_name not in manufacturers:
                cur.execute("INSERT INTO Manufacturers (name) VALUES (?)", (manufacturer_name,))
                manufacturer_id = cur.lastrowid
                manufacturers[manufacturer_name] = manufacturer_id
            else:
                manufacturer_id = manufacturers[manufacturer_name]

            if (manufacturer_id, model_name) not in models:
                cur.execute("INSERT INTO Models (name, manufacturer_id) VALUES (?, ?)", (model_name, manufacturer_id))
                model_id = cur.lastrowid
                models[(manufacturer_id, model_name)] = model_id
            else:
                model_id = models[(manufacturer_id, model_name)]

            cur.execute("""
                INSERT INTO Cars (model_id, engine_size, fuel_type, year_of_manufacture, mileage) 
                VALUES (?, ?, ?, ?, ?)
            """, (model_id, row['engine_size'], row['fuel_type'], row['year_of_manufacture'], row['mileage']))
            car_id = cur.lastrowid

            cur.execute("INSERT INTO Sales (car_id, price) VALUES (?, ?)", (car_id, row['price']))

    conn.commit()
    conn.close()
    print("Database setup complete.")

if __name__ == '__main__':
    main()
