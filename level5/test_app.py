import os, tempfile
os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")
from app import app

c = app.test_client()
good = {"name": "Test User", "age": "25", "phone": "9876543210", "camp": "Eye Screening Camp"}
assert c.get("/").status_code == 200
assert c.post("/register", data=good).status_code == 200
assert c.post("/register", data=good).status_code == 409
assert c.post("/register", data={**good, "age": "abc"}).status_code == 400
assert c.get("/admin").status_code == 401
assert b"Test User" in c.get("/admin", auth=("admin", "admin123")).data
c.post("/admin/delete/1", auth=("admin", "admin123"))
assert b"No registrations yet" in c.get("/admin", auth=("admin", "admin123")).data
print("All tests passed")
