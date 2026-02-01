

## Project Structure

- `app.py`: The main Flask application. It exposes an endpoint (`/query`) to receive and execute SQL queries.
- `database_setup.py`: A utility script to create the SQLite database and populate it from `car_sales_data.csv`.
- `car_sales.db`: The SQLite database file.
- `car_sales_data.csv`: The raw CSV data from Kaggle.
- `templates/index.html`: The single HTML page for the frontend interface.
- `static/`: Contains the frontend assets.
  - `app.js`: Handles fetching data from the backend based on user input and dynamically rendering the results table with pagination.
  - `style.css`: Provides basic styling for the application.
- `requirements.txt`: A list of the required Python packages.
- `devserver.sh`: A convenience script for starting the Flask development server.

## Database Schema

The data is structured into four tables within `car_sales.db`:

- **Manufacturers**: `manufacturer_id` (PK), `name`
- **Models**: `model_id` (PK), `name`, `manufacturer_id` (FK)
- **Cars**: `car_id` (PK), `model_id` (FK), `engine_size`, `fuel_type`, `year_of_manufacture`, `mileage`
- **Sales**: `sale_id` (PK), `car_id` (FK), `price`

## How it Works

1.  **User Interface**: The user enters a standard SQL query into the input box on the web page.
2.  **Backend Request**: The JavaScript in `app.js` sends this query to the `/query` endpoint of the Flask backend.
3.  **Database Query**: The Flask application receives the query, validates it, and executes it against the `car_sales.db` SQLite database. It also handles pagination.
4.  **Display Results**: The backend returns the query results as JSON, which the JavaScript then uses to dynamically build and display a table on the web page. The user can navigate through pages of the result set.

## How to Run the Project

1.  **Activate the Virtual Environment:**
    ```bash
    source .venv/bin/activate
    ```
2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Set up the Database:**
    (Run this once to create and populate `car_sales.db`)
    ```bash
    python database_setup.py
    ```
4.  **Start the Server:**
    ```bash
    ./devserver.sh
    ```
5.  Open the web preview panel in your IDE or navigate to the URL provided by the development server.

## Future Enhancements

- Add query filters in the backend for users who are not familiar with SQL.
- Implement more advanced frontend features like sorting by columns.
- Add chart visualizations based on query results using a library like Chart.js.
- Replace the simple query input with a more structured query builder UI.
