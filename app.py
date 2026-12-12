from flask import Flask, request, jsonify, render_template, redirect, url_for, session, flash
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.secret_key = "wayora_secret_key_change_later"
@app.route("/")
def home():
    return render_template("index.html")
# DATABASE CONNECTION
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="wayora_db",
        port=3307
    )

 
# HOME PAGE
@app.route("/routes")
def routes_page():
    places = get_places_data()
    return render_template("routes.html", places=places)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/demo-login")
def demo_login():
    return render_template("demo_login.html")


# SIGN UP

@app.route("/signup", methods=["POST"])
def signup():

    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if not full_name or not email or not password:
        return "Please fill all fields!"

    if len(password) < 8:
        return "Password must be at least 8 characters!"

    password_hash = generate_password_hash(password)

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (full_name, email, password_hash) VALUES (%s, %s, %s)",
            (full_name, email, password_hash)
        )

        conn.commit()
        return "Account created successfully!"

    except mysql.connector.IntegrityError:
        return "This email is already registered!"

    finally:
        cursor.close()
        conn.close()


@app.route("/explore")
def explore():
    places = get_places_data()
    return render_template("explore.html", places=places)


#PLACE DETAILS
@app.route("/place/<int:place_id>")
def place_details(place_id):
    places = get_places_data()
    place = next(
        (p for p in places if p["id"] == place_id),
        None
    )

    if place:
        return render_template("place_details.html", place=place)

    return "Place not found"

# SHOW ALL PLACES 
@app.route("/places")
def get_places():
    return jsonify(get_places_data())


# SEARCH PLACES  
@app.route("/search")
def search_places():
    query = request.args.get("q", "").lower()

    places = get_places_data()

    results = [
        place for place in places
        if query in place["name"].lower()
    ]

    return jsonify(results)



def get_demo_places():
    return [
        {
            "id": 1, "name": "Junagarh Fort",
            "description": "Explore the beautiful historic fort of Bikaner.",
            "category": "Attractions", "address": "Bikaner, Rajasthan",
            "image": "attractionns image.jpg", "rating": 4.5,
            "location": "Bikaner", "distance": "4.1 km"
        },
        {
            "id": 2, "name": "Central Park",
            "description": "A peaceful place to relax and enjoy nature.",
            "category": "Park", "address": "Bikaner, Rajasthan",
            "image": "park image.jpg", "rating": 4.2,
            "location": "Bikaner", "distance": "2 km"
        },
        {
            "id": 3, "name": "Hotel",
            "description": "Find comfortable accommodation in Bikaner.",
            "category": "Hotel", "address": "Bikaner, Rajasthan",
            "image": "hotel image.jpg", "rating": 4.0,
            "location": "Bikaner", "distance": "3 km"
        },
        {
            "id": 4, "name": "Restaurant",
            "description": "Discover places to enjoy delicious food.",
            "category": "Restaurant", "address": "Bikaner, Rajasthan",
            "image": "restaurant image.jpg", "rating": 4.2,
            "location": "Bikaner", "distance": "2 km"
        },
        {
            "id": 5, "name": "Shopping",
            "description": "Explore shopping destinations in the city.",
            "category": "Shopping", "address": "Bikaner, Rajasthan",
            "image": "shopping image.jpg", "rating": 4.0,
            "location": "Bikaner", "distance": "3 km"
        },
        {
            "id": 6, "name": "Laxmi Niwas Palace",
            "description": "Visit the magnificent palace in Bikaner.",
            "category": "Attractions", "address": "Bikaner, Rajasthan",
            "image": "attractionns image.jpg", "rating": 4.5,
            "location": "Bikaner", "distance": "5 km"
        },
        {
            "id": 7, "name": "Bhandasar Jain Temple",
            "description": "Explore the historic Jain temple.",
            "category": "Attractions", "address": "Bikaner, Rajasthan",
            "image": "attractionns image.jpg", "rating": 4.5,
            "location": "Bikaner", "distance": "3 km"
        },
        {
            "id": 8, "name": "Shiv Bari Temple",
            "description": "Visit a famous temple in Bikaner.",
            "category": "Attractions", "address": "Bikaner, Rajasthan",
            "image": "attractionns image.jpg", "rating": 4.2,
            "location": "Bikaner", "distance": "6 km"
        },
        {
            "id": 9, "name": "Gajner Palace",
            "description": "Discover the beautiful heritage palace.",
            "category": "Attractions", "address": "Gajner, Bikaner",
            "image": "attractionns image.jpg", "rating": 4.4,
            "location": "Bikaner", "distance": "30 km"
        }
    ]


def get_places_data():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM places")
        places = cursor.fetchall()
        cursor.close()
        conn.close()
        return places
    except Exception:
        return get_demo_places()


# ROUTES 

routes = [
       {
        "id": 1,
        "source": "Railway Station",
        "destination": "City Hospital",
        "distance": "3.2 km",
        "time": "10 minutes",
        "transport": "Car"
    },
    {
        "id": 2,
        "source": "Railway Station",
        "destination": "Junagarh Fort",
        "distance": "4.1 km",
        "time": "15 minutes",
        "transport": "Car"
    },
    {
        "id": 3,
        "source": "Main Market",
        "destination": "Central Park",
        "distance": "2.5 km",
        "time": "8 minutes",
        "transport": "Bike"
    }
]        


# EMERGENCY 
emergency_services = [
{
    "id" : 1,
    "name" : "police",
    "number" : "100"
},
{
    "id" : 2,
    "name" : "Ambulance",
    "number" : "108"
},
{
    "id" : 3,
    "name" : "Fire Bridage",
    "number" : "101"
},
{
    "id" : 4,
    "name" : "Women Helpline",
    "number" : "181"
},
]

@app.route("/emergency")
def emergency():
    return jsonify(emergency_services)

# CONTACT FORM 

@app.route("/contact", methods=["POST"])
def conatact():

    data =  request.get_json()

    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    return jsonify({
        "message" : "Contact request recieved",
        "name" : name,
        "email" : email,
        "user message" : message
    })

# SIGN IN 


# SIGN IN

@app.route("/signin", methods=["POST"])
def signin():

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE email = %s",
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user and check_password_hash(user["password_hash"], password):

        session["user_id"] = user["id"]
        session["full_name"] = user["full_name"]

        return redirect(url_for("explore"))

    return "Invalid email or password!"

# RUN FLASK SERVER 

if __name__ == "__main__":
    app.run(debug = True)        

 
    