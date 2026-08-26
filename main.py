from flask import Flask, jsonify
import mysql.connector
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app)

# Database configuration
# Update these details to match your local MySQL setup
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root', # Guessing the password might be 'root'
    'database': 'sakila' # Changed to sakila based on your screenshot
}

@app.route('/', methods=['GET'])
@app.route('/hello', methods=['GET'])
def hello_endpoint():
    """
    Test endpoint
    ---
    responses:
      200:
        description: Returns a friendly greeting message
    """
    return jsonify({"message": "hii"}), 200

@app.route('/customers', methods=['GET'])
def get_customers():
    """
    Get customer data from database
    ---
    responses:
      200:
        description: A list of customers with 7 columns
      500:
        description: Database connection error
    """

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        # We select exactly 7 columns from the sakila customer table
        cursor.execute("SELECT customer_id, store_id, first_name, last_name, email, create_date, last_update FROM customer")
        customers = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(customers), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)