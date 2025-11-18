from typing import Dict, List, Any
from collections import defaultdict


class Database:
    def __init__(self):
        """Initialize empty database."""
        self.tables = {}  # table_name -> {"schema": Dict, "records": Dict[id -> record], "indexes": Dict}
        self.next_ids = defaultdict(int)  # table_name -> next_id

    def create_table(self, table_name: str, schema: Dict[str, type]) -> bool:
        """Create a table with schema."""
        if table_name in self.tables:
            return False

        self.tables[table_name] = {
            "schema": schema,
            "records": {},
            "indexes": {}  # column_name -> {value -> set of record_ids}
        }
        self.next_ids[table_name] = 1
        return True

    def insert(self, table_name: str, record: Dict) -> int:
        """Insert record into table."""
        if table_name not in self.tables:
            return -1

        table = self.tables[table_name]
        schema = table["schema"]

        # Validate types
        for column, value in record.items():
            if column not in schema:
                return -1
            expected_type = schema[column]
            if not isinstance(value, expected_type):
                return -1

        # Generate ID
        record_id = self.next_ids[table_name]
        self.next_ids[table_name] += 1

        # Store record with ID
        full_record = {"id": record_id, **record}
        table["records"][record_id] = full_record

        # Update indexes
        for column, index in table["indexes"].items():
            if column in record:
                value = record[column]
                if value not in index:
                    index[value] = set()
                index[value].add(record_id)

        return record_id

    def select(self, table_name: str, conditions: Dict = None) -> List[Dict]:
        """Select records matching conditions."""
        if table_name not in self.tables:
            return []

        table = self.tables[table_name]
        records = table["records"]

        # No conditions = return all
        if conditions is None or len(conditions) == 0:
            return list(records.values())

        # Try to use index for first condition
        results = None
        indexed_column = None

        for column, value in conditions.items():
            if column in table["indexes"]:
                indexed_column = column
                index = table["indexes"][column]
                if value in index:
                    results = {rid for rid in index[value]}
                else:
                    results = set()
                break

        # If no index used, start with all records
        if results is None:
            results = set(records.keys())

        # Filter by all conditions
        matching_records = []
        for record_id in results:
            record = records[record_id]
            matches = True

            for column, value in conditions.items():
                if column not in record or record[column] != value:
                    matches = False
                    break

            if matches:
                matching_records.append(record)

        return matching_records

    def update(self, table_name: str, record_id: int, updates: Dict) -> bool:
        """Update specific record."""
        if table_name not in self.tables:
            return False

        table = self.tables[table_name]
        records = table["records"]

        if record_id not in records:
            return False

        record = records[record_id]
        schema = table["schema"]

        # Validate types
        for column, value in updates.items():
            if column not in schema:
                return False
            expected_type = schema[column]
            if not isinstance(value, expected_type):
                return False

        # Update indexes for changed values
        for column, new_value in updates.items():
            if column in table["indexes"]:
                index = table["indexes"][column]
                old_value = record.get(column)

                # Remove from old value's index
                if old_value is not None and old_value in index:
                    index[old_value].discard(record_id)

                # Add to new value's index
                if new_value not in index:
                    index[new_value] = set()
                index[new_value].add(record_id)

        # Update record
        record.update(updates)
        return True

    def delete(self, table_name: str, record_id: int) -> bool:
        """Delete specific record."""
        if table_name not in self.tables:
            return False

        table = self.tables[table_name]
        records = table["records"]

        if record_id not in records:
            return False

        record = records[record_id]

        # Remove from indexes
        for column, index in table["indexes"].items():
            if column in record:
                value = record[column]
                if value in index:
                    index[value].discard(record_id)

        # Delete record
        del records[record_id]
        return True

    def create_index(self, table_name: str, column: str) -> bool:
        """Create index on column."""
        if table_name not in self.tables:
            return False

        table = self.tables[table_name]

        if column not in table["schema"]:
            return False

        if column in table["indexes"]:
            return False  # Index already exists

        # Build index
        index = {}
        for record_id, record in table["records"].items():
            if column in record:
                value = record[column]
                if value not in index:
                    index[value] = set()
                index[value].add(record_id)

        table["indexes"][column] = index
        return True

    def get_table_info(self, table_name: str) -> Dict:
        """Get table metadata."""
        if table_name not in self.tables:
            return {}

        table = self.tables[table_name]

        return {
            "row_count": len(table["records"]),
            "schema": table["schema"],
            "indexes": list(table["indexes"].keys())
        }

    def join(self, table1: str, table2: str, on_column: str) -> List[Dict]:
        """Inner join two tables on a common column."""
        if table1 not in self.tables or table2 not in self.tables:
            return []

        t1 = self.tables[table1]
        t2 = self.tables[table2]

        # Check column exists in both schemas
        if on_column not in t1["schema"] or on_column not in t2["schema"]:
            return []

        results = []

        # Build index on table2 for join column if not exists
        t2_index = {}
        for record_id, record in t2["records"].items():
            if on_column in record:
                value = record[on_column]
                if value not in t2_index:
                    t2_index[value] = []
                t2_index[value].append(record)

        # Join
        for record1 in t1["records"].values():
            if on_column not in record1:
                continue

            join_value = record1[on_column]

            if join_value in t2_index:
                for record2 in t2_index[join_value]:
                    # Merge records, prefixing with table names for conflicts
                    joined = {}

                    for key, value in record1.items():
                        joined[f"{table1}.{key}"] = value

                    for key, value in record2.items():
                        joined[f"{table2}.{key}"] = value

                    results.append(joined)

        return results
