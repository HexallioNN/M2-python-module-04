if __name__ == "__main__":
    print("=== CYBER ARCHIEVES - DATA RECOVERY SYSTEM ===")
    print()
    try:
        print("Accessing Storage Vault: ancient_fragment.txt")
        with open("ancient_fragment.txt", "r") as f:
            print("Connection established...")
            print()
            print("RECOVERED DATA:")
            for x in f:
                print(x.rstrip())
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
    print()
    print("Data recovery complete. Storage unit disconnected.")
