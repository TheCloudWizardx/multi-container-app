# Flask App with Persistent Storage using Docker Volumes

This project demonstrates **data persistence in Docker** using a **Flask application**, **SQLite database**, and **Docker named volumes**.

The visit count continues even after stopping, removing, and recreating the container — proving that **data lives outside the container**.

---

## 🚀 What This Project Demonstrates

- Containers are **ephemeral**
- Data should be stored in **Docker volumes**
- How stateful applications work in a containerized environment
- Real-world pattern used by databases and backend services

---

## 📁 Project Structure

    flask-persistent/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    └── README.md



---

## 🛠️ Tech Stack

- Python 3.11
- Flask 3.0
- SQLite
- Docker
- Docker Named Volumes

---

## 🌐 Application Endpoints

| Endpoint | Description |
|--------|-------------|
| `/` | Records a visit and shows total visit count |
| `/visits` | Returns the last 10 visits as JSON |

---

## 🐳 Build the Docker Image

```bash
docker build -t flask-persistent .
▶️ Run the Application with Persistent Storage
docker run -d \
  --name flask-db \
  -p 5000:5000 \
  -v flask-db-data:/data \
  flask-persistent
Explanation
flask-db-data is a Docker named volume

Mounted to /data inside the container

SQLite database is stored at /data/app.db

🔁 Test Data Persistence
Visit the app multiple times
curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
View stored visits
curl http://localhost:5000/visits
♻️ Recreate the Container (Without Data Loss)
docker stop flask-db
docker rm flask-db
Start a new container using the same volume:

docker run -d \
  --name flask-db-new \
  -p 5000:5000 \
  -v flask-db-data:/data \
  flask-persistent
Visit again:

curl http://localhost:5000
✅ Visit count continues from where it left off.

🧠 Key Takeaway
Containers are temporary. Volumes are persistent.

This is the same storage pattern used by real-world systems like databases and Kubernetes Persistent Volumes.
