import os
import sys

# Ensure the src directory is in the path for testing without installing
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from toondb import ToonDBClient, ToonDBError

def main():
    print("Starting ToonDB SDK Smoke Test")
    
    # Normally you would use environment variables or pass credentials directly
    client = ToonDBClient(
        base_url=os.environ.get("TOONDB_URL", "http://localhost:8080"),
        username=os.environ.get("TOONDB_USER", "admin"),
        password=os.environ.get("TOONDB_PASS", "password")
    )

    try:
        # Create collection
        print("1. Create collection")
        try:
            client.create_collection("smoke_test", schema={"type": "object"})
        except Exception as e:
            print(f"Warning: could not create collection (might exist): {e}")

        # Insert document
        print("2. Insert document")
        client.insert("smoke_test", {"id": 1, "name": "Bugs Bunny"})

        # Find document
        print("3. Find document")
        docs = client.find("smoke_test", {"name": "Bugs Bunny"})
        print(f"   Found: {docs}")

        # Update document
        print("4. Update document")
        client.update("smoke_test", {"name": "Bugs Bunny"}, {"name": "Bugs Bunny", "status": "active"})

        # Dump
        print("5. Dump collection")
        dump = client.dump("smoke_test")
        print(f"   Dump length: {len(dump) if dump else 0}")

        # Delete document
        print("6. Delete document")
        client.delete("smoke_test", {"name": "Bugs Bunny"})
        
        print("Smoke test completed successfully!")

    except ToonDBError as e:
        print(f"Smoke test failed with ToonDB error: {e}")
    except Exception as e:
        print(f"Smoke test failed with unexpected error: {e}")

if __name__ == "__main__":
    main()
