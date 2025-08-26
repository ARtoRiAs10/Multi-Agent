# test_tool.py
from tools.custom_search_tool import search_ddg
import time

print("--- Testing the custom search tool directly ---")
query = "What is CrewAI?"

start_time = time.time()
results = search_ddg(query)
end_time = time.time()

print(f"\nSearch for '{query}' took {end_time - start_time:.2f} seconds.\n")

if "Error" in results or not results:
    print("Test FAILED. The tool returned an error or empty result.")
else:
    print("Test PASSED. The tool returned the following results:")
    print("-" * 20)
    print(results)