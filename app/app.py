from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate

app = FastAPI()

text_posts = {
    1: {
        "title": "Getting Started with Docker",
        "content": "Docker is a platform that allows you to package applications into containers for easy deployment.",
    },
    2: {
        "title": "Understanding REST APIs",
        "content": "REST APIs enable communication between client and server using HTTP methods like GET, POST, PUT, DELETE.",
    },
    3: {
        "title": "Introduction to Machine Learning",
        "content": "Machine learning is a subset of AI that allows systems to learn from data without being explicitly programmed.",
    },
    4: {
        "title": "Flask vs Django",
        "content": "Flask is lightweight and flexible, while Django is a full-featured framework with built-in tools.",
    },
    5: {
        "title": "Async Programming in Python",
        "content": "Async programming helps improve performance by allowing tasks to run concurrently using asyncio.",
    },
    6: {
        "title": "What is Celery?",
        "content": "Celery is an asynchronous task queue used to handle background jobs in Python applications.",
    },
    7: {
        "title": "Introduction to Kubernetes",
        "content": "Kubernetes is a container orchestration platform that automates deployment, scaling, and management.",
    },
    8: {
        "title": "Data Structures Basics",
        "content": "Common data structures include arrays, linked lists, stacks, queues, trees, and graphs.",
    },
    9: {
        "title": "System Design Basics",
        "content": "System design involves designing scalable, reliable, and maintainable systems.",
    },
    10: {
        "title": "What is RAG?",
        "content": "Retrieval-Augmented Generation combines retrieval systems with LLMs to improve response accuracy.",
    },
    11: {
        "title": "Edge Case: Empty Content",
        "content": "",
    },
    12: {
        "title": "Edge Case: Long Content",
        "content": "This is a very long post. " * 50,
    },
    13: {
        "title": "Debugging Tips",
        "content": "Use logging, breakpoints, and systematic testing to identify and fix bugs effectively.",
    },
    14: {
        "title": "Python Logging Best Practices",
        "content": "Use structured logging, log levels, and tools like Loguru for better observability.",
    },
    15: {
        "title": "Handling Errors Gracefully",
        "content": "Always handle exceptions properly to prevent crashes and improve user experience.",
    },
    16: {
        "title": "Database Indexing",
        "content": "Indexes improve query performance but come with storage and write overhead.",
    },
    17: {
        "title": "Microservices Architecture",
        "content": "Microservices break applications into smaller, independent services that communicate over APIs.",
    },
    18: {
        "title": "CI/CD Pipelines",
        "content": "Continuous Integration and Deployment automate testing and deployment workflows.",
    },
    19: {
        "title": "Security Best Practices",
        "content": "Always validate inputs, use HTTPS, and follow authentication and authorization standards.",
    },
    20: {
        "title": "Caching Strategies",
        "content": "Caching improves performance by storing frequently accessed data in memory.",
    },
}

@app.get("/home")
def home():
    return {"message": "Welcome to the FastAPI application"}


