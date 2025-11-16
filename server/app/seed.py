import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.orm import Session
from app.db import SessionLocal, engine
from app.models import Base, Technology, Topic, Example, AdminUser
from app.auth import get_password_hash


def create_admin_user(db: Session):
    admin = db.query(AdminUser).filter(AdminUser.username == "admin").first()
    if not admin:
        admin = AdminUser(
            username="admin",
            email="admin@example.com",
            hashed_password=get_password_hash("admin123"),
            is_active=1
        )
        db.add(admin)
        db.commit()
        print("Created admin user: admin / admin123")
    else:
        print("Admin user already exists")


def seed_python(db: Session):
    tech = Technology(
        slug="python",
        name="Python",
        short_description="High-level programming language",
        description="Python is a high-level, interpreted programming language with dynamic semantics.",
        icon_path="/icons/python.svg"
    )
    db.add(tech)
    db.flush()
    
    topic1 = Topic(
        tech_id=tech.id,
        title="Variables and Data Types",
        excerpt="Understanding Python variables and basic data types",
        content="Python is dynamically typed, meaning you don't need to declare variable types.",
        order_index=1
    )
    db.add(topic1)
    db.flush()
    
    db.add(Example(
        topic_id=topic1.id,
        type="code",
        language="python",
        snippet="# Basic variables\nname = 'John'\nage = 30\nheight = 1.75\nis_active = True",
        explanation="Examples of different data types in Python"
    ))
    
    topic2 = Topic(
        tech_id=tech.id,
        title="Lists and List Comprehensions",
        excerpt="Working with Python lists",
        content="Lists are ordered, mutable collections in Python.",
        order_index=2
    )
    db.add(topic2)
    db.flush()
    
    db.add(Example(
        topic_id=topic2.id,
        type="code",
        language="python",
        snippet="# List comprehension\nnumbers = [1, 2, 3, 4, 5]\nsquares = [x**2 for x in numbers]\nprint(squares)  # [1, 4, 9, 16, 25]",
        explanation="Create a new list by squaring each number"
    ))
    
    topic3 = Topic(
        tech_id=tech.id,
        title="Functions",
        excerpt="Defining and using functions in Python",
        content="Functions are defined using the def keyword.",
        order_index=3
    )
    db.add(topic3)
    db.flush()
    
    db.add(Example(
        topic_id=topic3.id,
        type="code",
        language="python",
        snippet="def greet(name, greeting='Hello'):\n    return f'{greeting}, {name}!'\n\nprint(greet('Alice'))  # Hello, Alice!\nprint(greet('Bob', 'Hi'))  # Hi, Bob!",
        explanation="Function with default parameter"
    ))


def seed_javascript(db: Session):
    tech = Technology(
        slug="javascript",
        name="JavaScript",
        short_description="Programming language for the web",
        description="JavaScript is a versatile programming language primarily used for web development.",
        icon_path="/icons/javascript.svg"
    )
    db.add(tech)
    db.flush()
    
    topic1 = Topic(
        tech_id=tech.id,
        title="Arrow Functions",
        excerpt="Modern function syntax in JavaScript",
        content="Arrow functions provide a concise syntax for writing function expressions.",
        order_index=1
    )
    db.add(topic1)
    db.flush()
    
    db.add(Example(
        topic_id=topic1.id,
        type="code",
        language="javascript",
        snippet="// Arrow function\nconst add = (a, b) => a + b;\nconsole.log(add(2, 3));  // 5\n\n// Arrow function with block body\nconst multiply = (a, b) => {\n    return a * b;\n};",
        explanation="Arrow functions are especially useful for callbacks"
    ))
    
    topic2 = Topic(
        tech_id=tech.id,
        title="Array Methods",
        excerpt="Common array manipulation methods",
        content="JavaScript provides many built-in methods for working with arrays.",
        order_index=2
    )
    db.add(topic2)
    db.flush()
    
    db.add(Example(
        topic_id=topic2.id,
        type="code",
        language="javascript",
        snippet="const numbers = [1, 2, 3, 4, 5];\n\n// Map\nconst doubled = numbers.map(n => n * 2);\n\n// Filter\nconst evens = numbers.filter(n => n % 2 === 0);\n\n// Reduce\nconst sum = numbers.reduce((acc, n) => acc + n, 0);",
        explanation="Common array methods: map, filter, reduce"
    ))


def seed_linux(db: Session):
    tech = Technology(
        slug="linux",
        name="Linux",
        short_description="Unix-like operating system",
        description="Linux is an open-source Unix-like operating system kernel.",
        icon_path="/icons/linux.svg"
    )
    db.add(tech)
    db.flush()
    
    topic1 = Topic(
        tech_id=tech.id,
        title="File Operations",
        excerpt="Common commands for file manipulation",
        content="Essential commands for working with files in Linux.",
        order_index=1
    )
    db.add(topic1)
    db.flush()
    
    db.add(Example(
        topic_id=topic1.id,
        type="command",
        language="bash",
        snippet="# List files\nls -la\n\n# Copy file\ncp source.txt destination.txt\n\n# Move/rename file\nmv old.txt new.txt\n\n# Delete file\nrm file.txt",
        explanation="Basic file operations in Linux"
    ))
    
    topic2 = Topic(
        tech_id=tech.id,
        title="Process Management",
        excerpt="Managing processes in Linux",
        content="Commands for viewing and controlling processes.",
        order_index=2
    )
    db.add(topic2)
    db.flush()
    
    db.add(Example(
        topic_id=topic2.id,
        type="command",
        language="bash",
        snippet="# List all processes\nps aux\n\n# View processes in real-time\ntop\n\n# Kill a process\nkill -9 PID\n\n# Find process by name\npgrep process_name",
        explanation="Common process management commands"
    ))
    
    topic3 = Topic(
        tech_id=tech.id,
        title="File Permissions",
        excerpt="Understanding and changing file permissions",
        content="Linux file permissions control who can read, write, and execute files.",
        order_index=3
    )
    db.add(topic3)
    db.flush()
    
    db.add(Example(
        topic_id=topic3.id,
        type="command",
        language="bash",
        snippet="# Change permissions (symbolic)\nchmod u+x script.sh\n\n# Change permissions (numeric)\nchmod 755 script.sh\n\n# Change owner\nchown user:group file.txt",
        explanation="File permission commands"
    ))


def seed_postgresql(db: Session):
    tech = Technology(
        slug="postgresql",
        name="PostgreSQL",
        short_description="Open-source relational database",
        description="PostgreSQL is a powerful, open-source object-relational database system.",
        icon_path="/icons/postgresql.svg"
    )
    db.add(tech)
    db.flush()
    
    topic1 = Topic(
        tech_id=tech.id,
        title="Basic SQL Queries",
        excerpt="SELECT, INSERT, UPDATE, DELETE operations",
        content="Fundamental SQL operations for data manipulation.",
        order_index=1
    )
    db.add(topic1)
    db.flush()
    
    db.add(Example(
        topic_id=topic1.id,
        type="code",
        language="sql",
        snippet="-- SELECT\nSELECT * FROM users WHERE age > 18;\n\n-- INSERT\nINSERT INTO users (name, email) VALUES ('John', 'john@example.com');\n\n-- UPDATE\nUPDATE users SET email = 'new@example.com' WHERE id = 1;\n\n-- DELETE\nDELETE FROM users WHERE id = 1;",
        explanation="Basic CRUD operations in PostgreSQL"
    ))
    
    topic2 = Topic(
        tech_id=tech.id,
        title="SQL Joins",
        excerpt="Combining data from multiple tables",
        content="Joins allow you to retrieve data from multiple tables.",
        order_index=2
    )
    db.add(topic2)
    db.flush()
    
    db.add(Example(
        topic_id=topic2.id,
        type="code",
        language="sql",
        snippet="-- INNER JOIN\nSELECT u.name, o.order_date\nFROM users u\nINNER JOIN orders o ON u.id = o.user_id;\n\n-- LEFT JOIN\nSELECT u.name, o.order_date\nFROM users u\nLEFT JOIN orders o ON u.id = o.user_id;",
        explanation="Different types of joins in SQL"
    ))


def seed_htmlcss(db: Session):
    tech = Technology(
        slug="html-css",
        name="HTML/CSS",
        short_description="Web page structure and styling",
        description="HTML provides structure, CSS provides styling for web pages.",
        icon_path="/icons/html-css.svg"
    )
    db.add(tech)
    db.flush()
    
    topic1 = Topic(
        tech_id=tech.id,
        title="Basic HTML Structure",
        excerpt="Essential HTML document structure",
        content="Every HTML document has a basic structure with head and body sections.",
        order_index=1
    )
    db.add(topic1)
    db.flush()
    
    db.add(Example(
        topic_id=topic1.id,
        type="code",
        language="html",
        snippet='<!DOCTYPE html>\n<html lang="en">\n<head>\n    <meta charset="UTF-8">\n    <title>Page Title</title>\n</head>\n<body>\n    <h1>Hello World</h1>\n    <p>This is a paragraph.</p>\n</body>\n</html>',
        explanation="Basic HTML5 document structure"
    ))
    
    topic2 = Topic(
        tech_id=tech.id,
        title="Flexbox Layout",
        excerpt="Modern CSS layout system",
        content="Flexbox is a one-dimensional layout method for arranging items.",
        order_index=2
    )
    db.add(topic2)
    db.flush()
    
    db.add(Example(
        topic_id=topic2.id,
        type="code",
        language="css",
        snippet=".container {\n    display: flex;\n    justify-content: space-between;\n    align-items: center;\n    gap: 1rem;\n}\n\n.item {\n    flex: 1;\n}",
        explanation="Basic flexbox container and item properties"
    ))
    
    topic3 = Topic(
        tech_id=tech.id,
        title="CSS Grid",
        excerpt="Two-dimensional layout system",
        content="CSS Grid is a powerful layout system for creating complex layouts.",
        order_index=3
    )
    db.add(topic3)
    db.flush()
    
    db.add(Example(
        topic_id=topic3.id,
        type="code",
        language="css",
        snippet=".grid-container {\n    display: grid;\n    grid-template-columns: repeat(3, 1fr);\n    grid-gap: 1rem;\n}\n\n.grid-item {\n    padding: 1rem;\n    background: #f0f0f0;\n}",
        explanation="Basic CSS Grid layout"
    ))


def main():
    print("Starting database seeding...")
    
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        create_admin_user(db)
        
        existing_techs = db.query(Technology).count()
        if existing_techs > 0:
            print(f"Database already has {existing_techs} technologies. Skipping seed.")
            return
        
        print("Seeding Python...")
        seed_python(db)
        
        print("Seeding JavaScript...")
        seed_javascript(db)
        
        print("Seeding Linux...")
        seed_linux(db)
        
        print("Seeding PostgreSQL...")
        seed_postgresql(db)
        
        print("Seeding HTML/CSS...")
        seed_htmlcss(db)
        
        db.commit()
        print("Database seeded successfully!")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
