# import time
# from contextlib import contextmanager
# import tempfile
# import shutil
# import os

# class DatabaseConnection:
#     def __init__(self, db_name):
#         self.db_name = db_name
#         self.connection = None
#         self.items = []

#     def __enter__(self):
#         print(f"Connecting to databse: {self.db_name}")
#         self.connection = f"Connection to {self.db_name}"
#         print(self.connection)
#         return self

#     def add_data(self, data):
#         self.items.append(data)
#         print(f"Item: {data} added.")

#     def list_data(self):
#         for item in self.items:
#             print(item)

#     def __exit__(self, exc_type, exc, tb):
#         print(f"Closing database connection: {self.db_name}")
#         if exc_type:
#             print(f"Exception occured: {exc}")
#             print("Rolling back transaction")
#         else:
#             print("Transaction completed successfully")

#         self.connection = None


# with DatabaseConnection("user_profiles") as db:
#     db.add_data("New World")
#     db.list_data()
#     print("Inserting user data...")
# print("Done")


# class SafeFileProcessor:
#     def __init__(self, filename, mode="r"):
#         self.filename = filename
#         self.mode = mode
#         self.file = None
#         self.start_time = None

#     def __enter__(self):
#         print(f"Opening file: {self.filename}")
#         self.start_time = time.time()

#         try:
#             self.file = open(self.filename, self.mode)
#             return self.file
#         except FileNotFoundError:
#             print(f"File {self.filename} not found!")
#             raise
#         except PermissionError:
#             print(f"Permission denied for {self.filename}")
#             raise

#     def __exit__(self, exc_type, exc, tb):
#         if self.file:
#             self.file.close()
#             print(f"{self.filename} closed!")

#             elapsed_time = time.time() - self.start_time
#             print(f"Total processing time: {elapsed_time:.2f} seconds")

#             if exc_type:
#                 print(f"Error during processing: {exc}")
#                 return False
#         print("File processing completed successfull")


# def process_user_data():
#     with SafeFileProcessor("context_users.txt", "r") as file:
#         print("Processing user data...")
#         for line_num, line in enumerate(file, 1):
#             time.sleep(0.3)
#             print(f" Line: {line_num}: {line.strip()}")
#             if line_num >= 3:
#                 break


# try:
#     process_user_data()
# except FileNotFoundError:
#     print("Creating demo file")
#     with open("context_users.txt", "w") as f:
#         f.write("Muzammil\nAyan\nShafaey\nSaad\nZain")


# @contextmanager
# def temporary_workspace(prefix="workspace_"):
#     temp_dir = tempfile.mkdtemp(prefix=prefix)
#     print(f"Created temporary workspace: {temp_dir}")

#     try:
#         yield temp_dir
#     finally:
#         print(f"Cleaning up workspace: {temp_dir}")
#         time.sleep(5)
#         shutil.rmtree(temp_dir)
#         print("Workspace cleanedup successfully.")


# with temporary_workspace("muzammil_data_") as workspace:
#     file1 = os.path.join(workspace, "processed_data.txt")
#     file2 = os.path.join(workspace, "results.json")

#     with open(file1, "w") as f:
#         f.write("Processed data for Muzammil\nProcessed data for Ayan")

#     with open(file2, "w") as f:
#         f.write('{"status": "complete", "records": 2}')

#     print(f"Created: {os.path.basename(file1)}")
#     print(f"Created: {os.path.basename(file2)}")

#     print("Processing files...")

# print("All files automatically cleaned up")
