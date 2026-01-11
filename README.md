# Late Show Flask API

Welcome to the Late Show API backend! This API manages episodes, guests, and their appearances on the show.

## Features

- **Episodes**: View lists of episodes and detailed information about each one.
- **Guests**: Browse the list of guests who have appeared on the show.
- **Appearances**: Record ratings for guests' appearances on specific episodes.

## Getting Started

Follow these instructions to get the project up and running on your local machine.


### Installation

1.  **Clone the repository** 
          git@github.com:binabdimalik/lateshow-Abdimalik-kulow.git

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Database Setup**
    The project uses SQLite. Run the following commands to initialize and migrate the database:
    ```bash
    flask db init
    flask db migrate -m "Initial migration"
    flask db upgrade
    ```

4.  **Seed Data**
    Populate the database with sample data:
    ```bash
    python seed.py
    ```

### Running the Application

Start the Flask development server:
```bash
flask run --port=5555
```

The API will be accessible at `http://localhost:5555`.


## Authors

Abdimalik Kulow
