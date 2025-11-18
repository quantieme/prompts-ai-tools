# Challenge 19: Database Schema Design & Query Builder

**Difficulty**: Hard
**Category**: System Design
**Estimated Time**: 35 minutes

## Problem

Design a simple in-memory database with table creation, indexes, and SQL-like queries.

## Requirements

Implement a `Database` class with the following functionality:

```python
class Database:
    def __init__(self):
        """Initialize empty database."""
        pass

    def create_table(self, table_name: str, schema: Dict[str, type]) -> bool:
        """
        Create a table with schema.

        Args:
            table_name: Name of table
            schema: Dict mapping column names to types (int, str, float, bool)

        Returns:
            True if created, False if table already exists
        """
        pass

    def insert(self, table_name: str, record: Dict) -> int:
        """
        Insert record into table.

        Args:
            table_name: Table to insert into
            record: Dict with column values

        Returns:
            Auto-generated record ID, or -1 if error
        """
        pass

    def select(self, table_name: str, conditions: Dict = None) -> List[Dict]:
        """
        Select records matching conditions.

        Args:
            table_name: Table to query
            conditions: Dict of column=value pairs (AND logic)

        Returns:
            List of matching records (each record includes 'id')
        """
        pass

    def update(self, table_name: str, record_id: int, updates: Dict) -> bool:
        """
        Update specific record.

        Args:
            table_name: Table name
            record_id: ID of record to update
            updates: Dict of column=new_value pairs

        Returns:
            True if updated, False if record not found
        """
        pass

    def delete(self, table_name: str, record_id: int) -> bool:
        """
        Delete specific record.

        Returns:
            True if deleted, False if not found
        """
        pass

    def create_index(self, table_name: str, column: str) -> bool:
        """
        Create index on column for faster queries.

        Returns:
            True if created, False if already exists or error
        """
        pass

    def get_table_info(self, table_name: str) -> Dict:
        """
        Get table metadata.

        Returns:
            Dict with: row_count, schema, indexes
        """
        pass

    def join(self, table1: str, table2: str, on_column: str) -> List[Dict]:
        """
        Inner join two tables on a common column.

        Args:
            table1, table2: Tables to join
            on_column: Column that exists in both tables

        Returns:
            List of joined records
        """
        pass
```

## Example

```python
db = Database()

# Create users table
db.create_table("users", {
    "name": str,
    "age": int,
    "email": str
})

# Insert users
user_id1 = db.insert("users", {"name": "Alice", "age": 30, "email": "alice@example.com"})
user_id2 = db.insert("users", {"name": "Bob", "age": 25, "email": "bob@example.com"})

# Select with conditions
results = db.select("users", {"age": 30})
# Returns: [{"id": 1, "name": "Alice", "age": 30, "email": "alice@example.com"}]

# Update record
db.update("users", user_id1, {"age": 31})

# Create index for faster queries
db.create_index("users", "email")

# Create orders table and join
db.create_table("orders", {"user_id": int, "product": str, "amount": float})
db.insert("orders", {"user_id": user_id1, "product": "Laptop", "amount": 999.99})

# Join users and orders
results = db.join("users", "orders", "user_id")
```

## Constraints

- Tables can have up to 100 columns
- Records can have up to 10,000 rows per table
- Index should improve query performance
- Type checking on insert/update
- Handle missing columns gracefully

## Evaluation Criteria

1. **Correctness**: All CRUD operations work
2. **Schema Validation**: Type checking enforced
3. **Indexes**: Index creation and usage for performance
4. **Joins**: Correct inner join implementation
5. **Edge Cases**: Handle non-existent tables/records, type mismatches
6. **Code Quality**: Clean implementation with proper data structures
