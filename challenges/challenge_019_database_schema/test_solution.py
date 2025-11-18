import pytest
from solution import Database


class TestDatabase:
    """Test suite for database implementation."""

    def test_create_table(self):
        """Test table creation."""
        db = Database()

        assert db.create_table("users", {"name": str, "age": int}) is True
        assert db.create_table("users", {"name": str}) is False  # Already exists

    def test_insert_basic(self):
        """Test basic insert."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        user_id = db.insert("users", {"name": "Alice", "age": 30})
        assert user_id == 1

    def test_insert_type_validation(self):
        """Test type validation on insert."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        # Wrong type
        assert db.insert("users", {"name": "Alice", "age": "thirty"}) == -1

        # Valid
        assert db.insert("users", {"name": "Alice", "age": 30}) > 0

    def test_insert_invalid_column(self):
        """Test inserting with invalid column."""
        db = Database()
        db.create_table("users", {"name": str})

        assert db.insert("users", {"name": "Alice", "invalid": 123}) == -1

    def test_select_all(self):
        """Test selecting all records."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        db.insert("users", {"name": "Alice", "age": 30})
        db.insert("users", {"name": "Bob", "age": 25})

        results = db.select("users")
        assert len(results) == 2

    def test_select_with_conditions(self):
        """Test selecting with conditions."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        db.insert("users", {"name": "Alice", "age": 30})
        db.insert("users", {"name": "Bob", "age": 25})
        db.insert("users", {"name": "Charlie", "age": 30})

        results = db.select("users", {"age": 30})
        assert len(results) == 2

        names = [r["name"] for r in results]
        assert "Alice" in names
        assert "Charlie" in names

    def test_select_multiple_conditions(self):
        """Test selecting with multiple conditions (AND logic)."""
        db = Database()
        db.create_table("users", {"name": str, "age": int, "city": str})

        db.insert("users", {"name": "Alice", "age": 30, "city": "NYC"})
        db.insert("users", {"name": "Bob", "age": 30, "city": "LA"})
        db.insert("users", {"name": "Charlie", "age": 25, "city": "NYC"})

        results = db.select("users", {"age": 30, "city": "NYC"})
        assert len(results) == 1
        assert results[0]["name"] == "Alice"

    def test_update(self):
        """Test updating records."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        user_id = db.insert("users", {"name": "Alice", "age": 30})

        assert db.update("users", user_id, {"age": 31}) is True

        results = db.select("users", {"age": 31})
        assert len(results) == 1
        assert results[0]["name"] == "Alice"

    def test_update_type_validation(self):
        """Test type validation on update."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        user_id = db.insert("users", {"name": "Alice", "age": 30})

        # Wrong type
        assert db.update("users", user_id, {"age": "thirty"}) is False

        # Valid
        assert db.update("users", user_id, {"age": 31}) is True

    def test_update_nonexistent(self):
        """Test updating non-existent record."""
        db = Database()
        db.create_table("users", {"name": str})

        assert db.update("users", 999, {"name": "Alice"}) is False

    def test_delete(self):
        """Test deleting records."""
        db = Database()
        db.create_table("users", {"name": str})

        user_id = db.insert("users", {"name": "Alice"})

        assert db.delete("users", user_id) is True

        results = db.select("users")
        assert len(results) == 0

    def test_delete_nonexistent(self):
        """Test deleting non-existent record."""
        db = Database()
        db.create_table("users", {"name": str})

        assert db.delete("users", 999) is False

    def test_create_index(self):
        """Test index creation."""
        db = Database()
        db.create_table("users", {"name": str, "email": str})

        assert db.create_index("users", "email") is True
        assert db.create_index("users", "email") is False  # Already exists

    def test_index_improves_query(self):
        """Test that index is used for queries."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        # Insert many records
        for i in range(100):
            db.insert("users", {"name": f"User{i}", "age": i % 10})

        # Create index
        db.create_index("users", "age")

        # Query should still work correctly
        results = db.select("users", {"age": 5})
        assert len(results) == 10

    def test_index_updated_on_insert(self):
        """Test that index is updated when new records inserted."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        db.create_index("users", "age")

        db.insert("users", {"name": "Alice", "age": 30})
        db.insert("users", {"name": "Bob", "age": 30})

        results = db.select("users", {"age": 30})
        assert len(results) == 2

    def test_index_updated_on_update(self):
        """Test that index is updated when records updated."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        db.create_index("users", "age")

        user_id = db.insert("users", {"name": "Alice", "age": 30})
        db.update("users", user_id, {"age": 31})

        # Old age should have no results
        assert len(db.select("users", {"age": 30})) == 0

        # New age should have result
        assert len(db.select("users", {"age": 31})) == 1

    def test_index_updated_on_delete(self):
        """Test that index is updated when records deleted."""
        db = Database()
        db.create_table("users", {"name": str, "age": int})

        db.create_index("users", "age")

        user_id = db.insert("users", {"name": "Alice", "age": 30})
        db.delete("users", user_id)

        results = db.select("users", {"age": 30})
        assert len(results) == 0

    def test_get_table_info(self):
        """Test getting table metadata."""
        db = Database()
        db.create_table("users", {"name": str, "age": int, "email": str})

        db.insert("users", {"name": "Alice", "age": 30, "email": "alice@test.com"})
        db.insert("users", {"name": "Bob", "age": 25, "email": "bob@test.com"})

        db.create_index("users", "email")

        info = db.get_table_info("users")

        assert info["row_count"] == 2
        assert info["schema"] == {"name": str, "age": int, "email": str}
        assert "email" in info["indexes"]

    def test_join_basic(self):
        """Test basic inner join."""
        db = Database()

        db.create_table("users", {"user_id": int, "name": str})
        db.create_table("orders", {"order_id": int, "user_id": int, "product": str})

        db.insert("users", {"user_id": 1, "name": "Alice"})
        db.insert("users", {"user_id": 2, "name": "Bob"})

        db.insert("orders", {"order_id": 101, "user_id": 1, "product": "Laptop"})
        db.insert("orders", {"order_id": 102, "user_id": 1, "product": "Mouse"})
        db.insert("orders", {"order_id": 103, "user_id": 2, "product": "Keyboard"})

        results = db.join("users", "orders", "user_id")

        assert len(results) == 3

        # Check that Alice's orders are present
        alice_orders = [r for r in results if r["users.name"] == "Alice"]
        assert len(alice_orders) == 2

    def test_join_no_matches(self):
        """Test join with no matching records."""
        db = Database()

        db.create_table("users", {"user_id": int, "name": str})
        db.create_table("orders", {"order_id": int, "user_id": int, "product": str})

        db.insert("users", {"user_id": 1, "name": "Alice"})
        db.insert("orders", {"order_id": 101, "user_id": 999, "product": "Laptop"})

        results = db.join("users", "orders", "user_id")
        assert len(results) == 0

    def test_join_invalid_column(self):
        """Test join with invalid column."""
        db = Database()

        db.create_table("users", {"user_id": int, "name": str})
        db.create_table("orders", {"order_id": int, "product": str})

        results = db.join("users", "orders", "user_id")
        assert len(results) == 0  # user_id doesn't exist in orders

    def test_multiple_types(self):
        """Test database with multiple data types."""
        db = Database()
        db.create_table("products", {
            "name": str,
            "price": float,
            "quantity": int,
            "available": bool
        })

        product_id = db.insert("products", {
            "name": "Laptop",
            "price": 999.99,
            "quantity": 5,
            "available": True
        })

        assert product_id > 0

        results = db.select("products", {"available": True})
        assert len(results) == 1
        assert results[0]["price"] == 999.99

    def test_complex_workflow(self):
        """Test complex workflow with multiple operations."""
        db = Database()

        # Create tables
        db.create_table("users", {"username": str, "email": str, "age": int})
        db.create_table("posts", {"user_id": int, "title": str, "likes": int})

        # Create indexes
        db.create_index("users", "email")
        db.create_index("posts", "user_id")

        # Insert users
        user1 = db.insert("users", {"username": "alice", "email": "alice@test.com", "age": 30})
        user2 = db.insert("users", {"username": "bob", "email": "bob@test.com", "age": 25})

        # Insert posts
        db.insert("posts", {"user_id": user1, "title": "First Post", "likes": 10})
        db.insert("posts", {"user_id": user1, "title": "Second Post", "likes": 5})
        db.insert("posts", {"user_id": user2, "title": "Bob's Post", "likes": 20})

        # Query
        alice = db.select("users", {"email": "alice@test.com"})
        assert len(alice) == 1

        # Join
        user_posts = db.join("users", "posts", "user_id")
        assert len(user_posts) == 3

        # Update
        db.update("posts", 1, {"likes": 15})

        # Verify update
        posts = db.select("posts", {"likes": 15})
        assert len(posts) == 1

        # Delete
        db.delete("posts", 2)

        # Verify deletion
        all_posts = db.select("posts")
        assert len(all_posts) == 2
