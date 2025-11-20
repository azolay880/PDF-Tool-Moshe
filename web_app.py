from tabu_extractor import extract_tabu_data

def main():
    path = input("Enter TABU file path: ").strip()
    try:
        data = extract_tabu_data(path)
        print("=== Extracted Data ===")
        for key, val in data.items():
            print(f"{key}: {val}")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
