from database.connection import database

users_collections = database.get_collection("users")
tasks_collections = database.get_collection("tasks")


