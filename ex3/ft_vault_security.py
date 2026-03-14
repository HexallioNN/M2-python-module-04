if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initializing secure vault access...")
    try:
        with open("classified_data.txt", "r") as f:
            print("Vault connection established with failsafe protocols\n")
            print("SECURE EXTRACTION:")
            for x in f:
                print(x.rstrip())
    except FileNotFoundError:
        print("ERROR: Storage vault not found.")
    with open("classified_data.txt", "a") as f:
        print("\nSECURE PRESERVATION:")
        print("[CLASSIFIED] New security protocols archived")
        f.write("\n[CLASSIFIED] New security protocols archived")
    print("Vault automatically sealed upon completion")
    print("\nAll vault operations completed with maximum security.")
