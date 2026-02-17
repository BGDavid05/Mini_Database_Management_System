import pymongo
import json
import random
import string
from datetime import datetime, timedelta
from pymongo import MongoClient
import os

# MongoDB connection - reads from MONGODB_URI env variable, defaults to localhost
MONGODB_URI = os.environ.get("MONGODB_URI", "mongodb://localhost:27017/")

def connect_to_mongodb():
    """Connect to MongoDB"""
    try:
        client = MongoClient(MONGODB_URI)
        # Test connection
        client.admin.command('ping')
        print("Successfully connected to MongoDB!")
        return client
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return None

def create_metadata_structure():
    """Create the metadata structure for our database"""
    metadata = {
        "tables": {
            "Universities": {
                "table_name": "Universities",
                "columns": [
                    {"name": "UniversityID", "type": "INT"},
                    {"name": "UniversityName", "type": "VARCHAR(100)"},
                    {"name": "City", "type": "VARCHAR(50)"},
                    {"name": "Country", "type": "VARCHAR(50)"},
                    {"name": "EstablishedYear", "type": "INT"},
                    {"name": "Ranking", "type": "INT"}
                ],
                "constraints": {
                    "primary_key": ["UniversityID"],
                    "unique_key": ["UniversityName"],
                    "foreign_keys": []
                },
                "indexes": [
                    {"name": "idx_university_city", "columns": ["City"]},
                    {"name": "idx_university_country", "columns": ["Country"]},
                    {"name": "idx_university_ranking", "columns": ["Ranking"]}
                ]
            },
            "Students": {
                "table_name": "Students",
                "columns": [
                    {"name": "StudentID", "type": "INT"},
                    {"name": "UniversityID", "type": "INT"},
                    {"name": "FirstName", "type": "VARCHAR(50)"},
                    {"name": "LastName", "type": "VARCHAR(50)"},
                    {"name": "Email", "type": "VARCHAR(100)"},
                    {"name": "BirthDate", "type": "DATE"},
                    {"name": "GPA", "type": "FLOAT"},
                    {"name": "Major", "type": "VARCHAR(50)"}
                ],
                "constraints": {
                    "primary_key": ["StudentID"],
                    "unique_key": ["Email"],
                    "foreign_keys": [
                        {
                            "column": "UniversityID",
                            "references": {
                                "table": "Universities",
                                "column": "UniversityID"
                            }
                        }
                    ]
                },
                "indexes": [
                    {"name": "idx_student_university", "columns": ["UniversityID"]},
                    {"name": "idx_student_email", "columns": ["Email"]},
                    {"name": "idx_student_gpa", "columns": ["GPA"]},
                    {"name": "idx_student_major", "columns": ["Major"]},
                    {"name": "idx_student_name", "columns": ["LastName", "FirstName"]}
                ]
            },
            "Courses": {
                "table_name": "Courses",
                "columns": [
                    {"name": "CourseID", "type": "INT"},
                    {"name": "UniversityID", "type": "INT"},
                    {"name": "CourseName", "type": "VARCHAR(100)"},
                    {"name": "CourseCode", "type": "VARCHAR(20)"},
                    {"name": "Credits", "type": "INT"},
                    {"name": "Department", "type": "VARCHAR(50)"},
                    {"name": "Difficulty", "type": "VARCHAR(20)"}
                ],
                "constraints": {
                    "primary_key": ["CourseID"],
                    "unique_key": ["CourseCode"],
                    "foreign_keys": [
                        {
                            "column": "UniversityID",
                            "references": {
                                "table": "Universities",
                                "column": "UniversityID"
                            }
                        }
                    ]
                },
                "indexes": [
                    {"name": "idx_course_university", "columns": ["UniversityID"]},
                    {"name": "idx_course_department", "columns": ["Department"]},
                    {"name": "idx_course_credits", "columns": ["Credits"]},
                    {"name": "idx_course_difficulty", "columns": ["Difficulty"]}
                ]
            },
            "Enrollments": {
                "table_name": "Enrollments",
                "columns": [
                    {"name": "EnrollmentID", "type": "INT"},
                    {"name": "StudentID", "type": "INT"},
                    {"name": "CourseID", "type": "INT"},
                    {"name": "EnrollmentDate", "type": "DATE"},
                    {"name": "Grade", "type": "VARCHAR(5)"},
                    {"name": "Semester", "type": "VARCHAR(20)"},
                    {"name": "Year", "type": "INT"},
                    {"name": "Status", "type": "VARCHAR(20)"}
                ],
                "constraints": {
                    "primary_key": ["EnrollmentID"],
                    "unique_key": [],
                    "foreign_keys": [
                        {
                            "column": "StudentID",
                            "references": {
                                "table": "Students",
                                "column": "StudentID"
                            }
                        },
                        {
                            "column": "CourseID",
                            "references": {
                                "table": "Courses",
                                "column": "CourseID"
                            }
                        }
                    ]
                },
                "indexes": [
                    {"name": "idx_enrollment_student", "columns": ["StudentID"]},
                    {"name": "idx_enrollment_course", "columns": ["CourseID"]},
                    {"name": "idx_enrollment_semester", "columns": ["Semester", "Year"]},
                    {"name": "idx_enrollment_grade", "columns": ["Grade"]},
                    {"name": "idx_enrollment_status", "columns": ["Status"]}
                ]
            }
        }
    }
    return metadata

def save_metadata_to_file(metadata, database_name="TestUniversity"):
    """Save metadata to JSON file like your system expects"""
    # Create MetaData directory if it doesn't exist
    metadata_dir = "MetaData"
    os.makedirs(metadata_dir, exist_ok=True)
    
    # Save to JSON file
    metadata_file = os.path.join(metadata_dir, f"{database_name}.json")
    with open(metadata_file, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=4, ensure_ascii=False)
    
    print(f"Metadata saved to {metadata_file}")

def generate_random_name():
    """Generate random company name"""
    prefixes = ["Royal", "Central", "Eastern", "Western", "National", "International", "Technical", "Metropolitan"]
    suffixes = ["Institute", "University", "College", "Academy", "School"]
    cities = ["Budapest", "Debrecen", "Szeged", "Pécs", "Miskolc", "Győr"]
    
    return f"{random.choice(prefixes)} {random.choice(cities)} {random.choice(suffixes)}"

def generate_random_first_name():
    """Generate random first name"""
    names = ["Anna", "Péter", "János", "Mária", "László", "Katalin", "András", "Eszter", 
             "Gábor", "Judit", "Zoltán", "Krisztina", "Tamás", "Andrea", "Róbert",
             "Éva", "Ferenc", "Ágnes", "István", "Ildikó", "Balázs", "Mónika"]
    return random.choice(names)

def generate_random_last_name():
    """Generate random last name"""
    names = ["Nagy", "Kovács", "Tóth", "Szabó", "Horváth", "Varga", "Kiss", "Molnár",
             "Németh", "Farkas", "Balogh", "Papp", "Takács", "Juhász", "Lakatos",
             "Mészáros", "Oláh", "Simon", "Rácz", "Fekete", "Szűcs", "Kerekes"]
    return random.choice(names)

def generate_random_email(first_name, last_name):
    """Generate random email"""
    domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "university.edu"]
    username = f"{first_name.lower()}.{last_name.lower()}{random.randint(1, 999)}"
    return f"{username}@{random.choice(domains)}"

def generate_random_date(start_year, end_year):
    """Generate random date between years"""
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)
    time_between = end_date - start_date
    days_between = time_between.days
    random_days = random.randrange(days_between)
    return start_date + timedelta(days=random_days)

def generate_universities_data(num_universities=50):
    """Generate university data"""
    universities = []
    cities = ["Budapest", "Debrecen", "Szeged", "Pécs", "Miskolc", "Győr", "Kecskemét", "Nyíregyháza", "Veszprém", "Sopron"]
    countries = ["Hungary", "Romania", "Slovakia", "Austria", "Slovenia"]
    
    for i in range(1, num_universities + 1):
        university = {
            "_id": str(i),
            "value": "#".join([
                generate_random_name(),
                random.choice(cities),
                random.choice(countries),
                str(random.randint(1900, 2000)),
                str(random.randint(1, 500))
            ])
        }
        universities.append(university)
    
    return universities

def generate_students_data(num_students=50000, num_universities=50):
    """Generate student data"""
    students = []
    majors = ["Computer Science", "Mathematics", "Physics", "Chemistry", "Biology", 
              "Engineering", "Business", "Economics", "Psychology", "Literature",
              "History", "Philosophy", "Medicine", "Law", "Architecture"]
    
    for i in range(1, num_students + 1):
        university_id = random.randint(1, num_universities)
        first_name = generate_random_first_name()
        last_name = generate_random_last_name()
        birth_date = generate_random_date(1998, 2005)
        
        student = {
            "_id": str(i),
            "value": "#".join([
                str(university_id),
                first_name,
                last_name,
                generate_random_email(first_name, last_name),
                birth_date.strftime('%Y-%m-%d'),
                f"{random.uniform(2.0, 4.0):.2f}",
                random.choice(majors)
            ])
        }
        students.append(student)
    
    return students

def generate_courses_data(num_courses=5000, num_universities=50):
    """Generate course data"""
    courses = []
    departments = ["Computer Science", "Mathematics", "Physics", "Chemistry", "Biology",
                  "Engineering", "Business", "Economics", "Psychology", "Literature"]
    difficulties = ["Easy", "Medium", "Hard", "Very Hard"]
    
    for i in range(1, num_courses + 1):
        university_id = random.randint(1, num_universities)
        department = random.choice(departments)
        
        course = {
            "_id": str(i),
            "value": "#".join([
                str(university_id),
                f"{department} {random.randint(100, 500)}",
                f"{department[:3].upper()}{random.randint(100, 599)}",
                str(random.choice([1, 2, 3, 4, 5, 6])),
                department,
                random.choice(difficulties)
            ])
        }
        courses.append(course)
    
    return courses

def generate_enrollments_data(num_enrollments=100000, num_students=50000, num_courses=5000):
    """Generate enrollment data"""
    enrollments = []
    grades = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D", "F"]
    semesters = ["Fall", "Spring", "Summer"]
    statuses = ["Enrolled", "Completed", "Dropped", "Withdrawn"]
    years = [2020, 2021, 2022, 2023, 2024, 2025]
    
    for i in range(1, num_enrollments + 1):
        student_id = random.randint(1, num_students)
        course_id = random.randint(1, num_courses)
        enrollment_date = generate_random_date(2020, 2025)
        
        enrollment = {
            "_id": str(i),
            "value": "#".join([
                str(student_id),
                str(course_id),
                enrollment_date.strftime('%Y-%m-%d'),
                random.choice(grades),
                random.choice(semesters),
                str(random.choice(years)),
                random.choice(statuses)
            ])
        }
        enrollments.append(enrollment)
    
    return enrollments

def create_indexes_for_collection(db, table_name, indexes_config):
    """Create MongoDB indexes for a collection"""
    collection = db[table_name]
    
    # Create index collections for each defined index
    for index_config in indexes_config:
        index_name = index_config["name"]
        index_columns = index_config["columns"]
        
        # Create index collection
        index_collection_name = f"{table_name}_{index_name}_ind"
        index_collection = db[index_collection_name]
        
        print(f"Creating index collection: {index_collection_name}")
        
        # Clear existing index data
        index_collection.delete_many({})
        
        # Build index from main collection data
        for doc in collection.find():
            # Parse document data
            primary_key = doc["_id"]
            values = doc["value"].split("#")
            
            # Map values to columns (this is simplified, you might need to adjust based on your exact schema)
            if table_name == "Universities":
                columns_map = {
                    "UniversityName": values[0] if len(values) > 0 else "",
                    "City": values[1] if len(values) > 1 else "",
                    "Country": values[2] if len(values) > 2 else "",
                    "EstablishedYear": values[3] if len(values) > 3 else "",
                    "Ranking": values[4] if len(values) > 4 else ""
                }
            elif table_name == "Students":
                columns_map = {
                    "UniversityID": values[0] if len(values) > 0 else "",
                    "FirstName": values[1] if len(values) > 1 else "",
                    "LastName": values[2] if len(values) > 2 else "",
                    "Email": values[3] if len(values) > 3 else "",
                    "BirthDate": values[4] if len(values) > 4 else "",
                    "GPA": values[5] if len(values) > 5 else "",
                    "Major": values[6] if len(values) > 6 else ""
                }
            elif table_name == "Courses":
                columns_map = {
                    "UniversityID": values[0] if len(values) > 0 else "",
                    "CourseName": values[1] if len(values) > 1 else "",
                    "CourseCode": values[2] if len(values) > 2 else "",
                    "Credits": values[3] if len(values) > 3 else "",
                    "Department": values[4] if len(values) > 4 else "",
                    "Difficulty": values[5] if len(values) > 5 else ""
                }
            elif table_name == "Enrollments":
                columns_map = {
                    "StudentID": values[0] if len(values) > 0 else "",
                    "CourseID": values[1] if len(values) > 1 else "",
                    "EnrollmentDate": values[2] if len(values) > 2 else "",
                    "Grade": values[3] if len(values) > 3 else "",
                    "Semester": values[4] if len(values) > 4 else "",
                    "Year": values[5] if len(values) > 5 else "",
                    "Status": values[6] if len(values) > 6 else ""
                }
            
            # Build index key
            if len(index_columns) == 1:
                index_key = columns_map.get(index_columns[0], "")
            else:
                # Composite index
                index_key = "$".join([columns_map.get(col, "") for col in index_columns])
            
            if index_key:
                # Check if this is a unique index
                is_unique = any(col in ["Email", "UniversityName", "CourseCode"] for col in index_columns)
                
                if is_unique:
                    # For unique indexes, just store the primary key
                    try:
                        index_collection.insert_one({
                            "_id": index_key,
                            "value": primary_key
                        })
                    except pymongo.errors.DuplicateKeyError:
                        # Skip duplicates for unique indexes
                        pass
                else:
                    # For non-unique indexes, append to existing or create new
                    existing = index_collection.find_one({"_id": index_key})
                    if existing:
                        # Append to existing value
                        existing_values = existing["value"].split("#")
                        if primary_key not in existing_values:
                            updated_value = existing["value"] + "#" + primary_key
                            index_collection.update_one(
                                {"_id": index_key},
                                {"$set": {"value": updated_value}}
                            )
                    else:
                        # Create new entry
                        index_collection.insert_one({
                            "_id": index_key,
                            "value": primary_key
                        })

def insert_data_in_batches(collection, data, batch_size=1000):
    """Insert data in batches to avoid memory issues"""
    total_inserted = 0
    
    for i in range(0, len(data), batch_size):
        batch = data[i:i + batch_size]
        try:
            result = collection.insert_many(batch, ordered=False)
            total_inserted += len(result.inserted_ids)
            print(f"Inserted batch {i//batch_size + 1}: {len(result.inserted_ids)} documents")
        except pymongo.errors.BulkWriteError as e:
            # Handle duplicate key errors and continue
            total_inserted += len([op for op in e.details['writeErrors'] if op['code'] != 11000])
            print(f"Batch {i//batch_size + 1}: Some duplicates skipped")
    
    return total_inserted

def main():
    """Main function to generate and upload data"""
    print("Starting MongoDB data generation...")
    
    # Connect to MongoDB
    client = connect_to_mongodb()
    if not client:
        return
    
    # Select database
    database_name = "TestUniversity"
    db = client[database_name]
    
    # Create and save metadata
    print("Creating metadata structure...")
    metadata = create_metadata_structure()
    save_metadata_to_file(metadata, database_name)
    
    # Generate and insert Universities (50)
    print("Generating Universities data...")
    universities = generate_universities_data(50)
    uni_collection = db["Universities"]
    uni_collection.delete_many({})  # Clear existing data
    total_uni = insert_data_in_batches(uni_collection, universities)
    print(f"Inserted {total_uni} universities")
    
    # Generate and insert Students (50,000)
    print("Generating Students data...")
    students = generate_students_data(50000, 50)
    student_collection = db["Students"]
    student_collection.delete_many({})  # Clear existing data
    total_students = insert_data_in_batches(student_collection, students)
    print(f"Inserted {total_students} students")
    
    # Generate and insert Courses (5,000)
    print("Generating Courses data...")
    courses = generate_courses_data(5000, 50)
    course_collection = db["Courses"]
    course_collection.delete_many({})  # Clear existing data
    total_courses = insert_data_in_batches(course_collection, courses)
    print(f"Inserted {total_courses} courses")
    
    # Generate and insert Enrollments (100,000)
    print("Generating Enrollments data...")
    enrollments = generate_enrollments_data(100000, 50000, 5000)
    enrollment_collection = db["Enrollments"]
    enrollment_collection.delete_many({})  # Clear existing data
    total_enrollments = insert_data_in_batches(enrollment_collection, enrollments)
    print(f"Inserted {total_enrollments} enrollments")
    
    # Create indexes for all tables
    print("Creating indexes...")
    for table_name, table_config in metadata["tables"].items():
        print(f"Creating indexes for {table_name}...")
        create_indexes_for_collection(db, table_name, table_config["indexes"])
    
    print(f"""
Data generation completed!
Database: {database_name}
- Universities: {total_uni}
- Students: {total_students}
- Courses: {total_courses}
- Enrollments: {total_enrollments}
Total records: {total_uni + total_students + total_courses + total_enrollments}

Indexes created for all tables.
Metadata saved to MetaData/{database_name}.json

You can now test your queries on this data!
    """)
    
    # Example queries to test
    print("\nExample queries you can test:")
    print("1. SELECT * FROM Students WHERE GPA > 3.5")
    print("2. SELECT s.FirstName, s.LastName, u.UniversityName FROM Students s JOIN Universities u ON s.UniversityID = u.UniversityID")
    print("3. SELECT Major, COUNT(*) FROM Students GROUP BY Major")
    print("4. SELECT * FROM Enrollments WHERE Grade = 'A+' AND Year = 2024")
    
    client.close()

if __name__ == "__main__":
    main()