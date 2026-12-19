from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///bluestock_mf.db")

with open("sql/queries.sql", "r") as file:
    sql_content = file.read()

queries = [
    q.strip()
    for q in sql_content.split(";")
    if q.strip()
]

print(f"Total queries found: {len(queries)}")

with engine.connect() as conn:
    for i, query in enumerate(queries, start=1):
        print("\n" + "=" * 70)
        print(f"QUERY {i}")
        print("=" * 70)

        try:
            result = conn.execute(text(query))
            rows = result.fetchmany(5)

            print("Execution: SUCCESS")
            print("Columns:", list(result.keys()))
            print("Sample rows:")

            for row in rows:
                print(row)

            print("Validation: Passed")

        except Exception as e:
            print("Execution: FAILED")
            print("Error:", e)
            break

print("\nSQL query validation completed.")
