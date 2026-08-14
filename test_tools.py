from src.tools import vtu_information

result = vtu_information.invoke(
    {
        "query": "latest VTU academic calendar 2026-27 first semester"
    }
)

print(result)