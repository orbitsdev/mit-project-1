import os
import streamlit as st
from pymongo import MongoClient
from dotenv import load_dotenv

# --- Load .env ---
load_dotenv()
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")

# --- Connect to MongoDB ---
@st.cache_resource
def get_db():
    client = MongoClient(MONGODB_URI)
    return client[DB_NAME]

try:
    db = get_db()
    connected = True
except Exception as e:
    connected = False
    st.error(f"MongoDB Connection Failed: {e}")

# --- UI Layout ---
st.set_page_config(page_title="University Interactive Dashboard", layout="wide")

# Sidebar
st.sidebar.title("📊 Dashboard Menu")
module = st.sidebar.radio("Select a Module:", ["Home", "Registrar", "Teacher", "Students"], index=0)

# --- Pages ---
if module == "Home":
    st.title("🏫 University Interactive Dashboard")
    if connected:
        st.success(f"Connected to MongoDB Atlas: `{DB_NAME}`")
        st.write("Collections:", db.list_collection_names())
    else:
        st.warning("No MongoDB connection yet. Check .env and internet access.")

elif module == "Registrar":
    st.title("Registrar Module")
    st.info("Placeholder for enrollment and admin tools.")

elif module == "Teacher":
    st.title("Teacher Module")
    st.info("Demo: Class list preview")
    if connected and "subjects" in db.list_collection_names():
        sample = list(db["subjects"].find({}, {"_id": 0}).limit(10))
        st.write(sample)

elif module == "Students":
    st.title("👩‍🎓 Students Module")
    option = st.radio("Select Student Option:", ["Grade Sheet", "Evaluation Sheet"])

    if option == "Grade Sheet":
        st.subheader("📑 Student Grade Sheet")
        if connected and "grades" in db.list_collection_names():
            pipeline = [
                {"$group": {"_id": "$StudentID", "AvgGrade": {"$avg": "$Grade"}}},
                {"$limit": 10}
            ]
            result = list(db["grades"].aggregate(pipeline))
            st.write(result)
        else:
            st.info("Collection 'grades' not found or not connected.")

    elif option == "Evaluation Sheet":
        st.subheader("📋 Student Evaluation Sheet")
        last = st.text_input("Last Name")
        first = st.text_input("First Name")
        mid = st.text_input("Middle Initial (optional)")

        if st.button("Search Student") and connected:
            query = {}
            if last: query["LastName"] = {"$regex": f"^{last}", "$options": "i"}
            if first: query["FirstName"] = {"$regex": f"^{first}", "$options": "i"}
            if mid: query["MiddleInitial"] = {"$regex": f"^{mid}", "$options": "i"}
            results = list(db["students"].find(query, {"_id": 0}).limit(10))
            st.success(f"Found {len(results)} matching student(s).")
            st.write(results)
