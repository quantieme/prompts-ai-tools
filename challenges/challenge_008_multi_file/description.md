# Challenge 008: Multi-File Library Design

## Task
Design a simple dependency injection container with multiple classes across separate concerns.

## Requirements
This challenge tests:
- Multi-file project structure
- Object-oriented design
- Dependency management
- Interface design
- Proper separation of concerns

## Architecture
```
solution/
├── __init__.py
├── container.py      # Main DI container
├── services.py       # Service interfaces
└── implementations.py # Concrete implementations
```

## Features
1. **Service Registration**: Register services with the container
2. **Dependency Resolution**: Automatically resolve dependencies
3. **Singleton Support**: Support singleton and transient lifetimes
4. **Interface-based**: Depend on abstractions, not concretions

## Example Usage
```python
container = Container()
container.register(ILogger, ConsoleLogger, lifetime="singleton")
container.register(IDatabase, SQLiteDatabase)
container.register(UserService, UserService)  # Auto-wire dependencies

user_service = container.resolve(UserService)
user_service.create_user("Alice")
```

## Complexity Level
This is a **real-world** problem testing:
- System design skills
- SOLID principles
- Multi-file organization
- Dependency management
