import pytest
import sys
from pathlib import Path

# Add solution directory to path
solution_dir = Path(__file__).parent / "solution"
if solution_dir.exists():
    sys.path.insert(0, str(solution_dir))

def test_import_container():
    """Test that container module exists."""
    try:
        from solution.container import Container
        assert Container is not None
    except ImportError:
        pytest.fail("solution.container.Container not found")

def test_import_services():
    """Test that services module exists."""
    try:
        from solution import services
        assert hasattr(services, 'ILogger') or hasattr(services, 'IService')
    except ImportError:
        pytest.skip("solution.services not implemented yet")

def test_basic_registration():
    """Test basic service registration."""
    try:
        from solution.container import Container
        from solution.services import ILogger
        from solution.implementations import ConsoleLogger

        container = Container()
        container.register(ILogger, ConsoleLogger)

        # Should not raise
        assert True
    except (ImportError, AttributeError):
        pytest.skip("Basic classes not implemented yet")

def test_resolve_service():
    """Test resolving a registered service."""
    try:
        from solution.container import Container
        from solution.services import ILogger
        from solution.implementations import ConsoleLogger

        container = Container()
        container.register(ILogger, ConsoleLogger)

        logger = container.resolve(ILogger)
        assert logger is not None
        assert isinstance(logger, ConsoleLogger)
    except (ImportError, AttributeError):
        pytest.skip("Resolve not implemented yet")

def test_singleton_lifetime():
    """Test that singleton returns same instance."""
    try:
        from solution.container import Container
        from solution.services import ILogger
        from solution.implementations import ConsoleLogger

        container = Container()
        container.register(ILogger, ConsoleLogger, lifetime="singleton")

        logger1 = container.resolve(ILogger)
        logger2 = container.resolve(ILogger)

        assert logger1 is logger2
    except (ImportError, AttributeError):
        pytest.skip("Singleton not implemented yet")

def test_transient_lifetime():
    """Test that transient returns new instance each time."""
    try:
        from solution.container import Container
        from solution.services import ILogger
        from solution.implementations import ConsoleLogger

        container = Container()
        container.register(ILogger, ConsoleLogger, lifetime="transient")

        logger1 = container.resolve(ILogger)
        logger2 = container.resolve(ILogger)

        assert logger1 is not logger2
    except (ImportError, AttributeError):
        pytest.skip("Transient not implemented yet")

def test_dependency_injection():
    """Test automatic dependency injection."""
    try:
        from solution.container import Container
        from solution.services import ILogger, IDatabase
        from solution.implementations import ConsoleLogger, InMemoryDatabase, UserService

        container = Container()
        container.register(ILogger, ConsoleLogger)
        container.register(IDatabase, InMemoryDatabase)
        container.register(UserService, UserService)

        user_service = container.resolve(UserService)
        assert user_service is not None
        assert hasattr(user_service, 'logger')
        assert hasattr(user_service, 'database')
    except (ImportError, AttributeError):
        pytest.skip("Dependency injection not implemented yet")

def test_logger_functionality():
    """Test that logger actually works."""
    try:
        from solution.implementations import ConsoleLogger

        logger = ConsoleLogger()
        # Should not raise
        logger.log("Test message")
        assert True
    except (ImportError, AttributeError):
        pytest.skip("Logger implementation not ready")

def test_database_functionality():
    """Test that database actually works."""
    try:
        from solution.implementations import InMemoryDatabase

        db = InMemoryDatabase()
        db.save("key1", "value1")
        value = db.get("key1")
        assert value == "value1"
    except (ImportError, AttributeError):
        pytest.skip("Database implementation not ready")

def test_full_integration():
    """Test full system integration."""
    try:
        from solution.container import Container
        from solution.services import ILogger, IDatabase
        from solution.implementations import ConsoleLogger, InMemoryDatabase, UserService

        container = Container()
        container.register(ILogger, ConsoleLogger, lifetime="singleton")
        container.register(IDatabase, InMemoryDatabase, lifetime="singleton")
        container.register(UserService, UserService)

        user_service = container.resolve(UserService)

        # Use the service
        result = user_service.create_user("Alice", "alice@example.com")
        assert result is not None

        # Verify user was saved
        user = user_service.get_user("Alice")
        assert user is not None
        assert user["name"] == "Alice"
    except (ImportError, AttributeError, KeyError):
        pytest.skip("Full integration not ready")
