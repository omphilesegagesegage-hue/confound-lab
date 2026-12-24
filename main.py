import subprocess
import sys

def run_script(script_name):
    print(f"\n>>> Running {script_name}...\n")
    subprocess.run([sys.executable, script_name], check=True)

def main():
    while True:
        print("\n=== CONFOUND-LAB MENU ===")
        print("1. Build SQLite database (build_db.py)")
        print("2. Run Reality Check analysis (analyze.py)")
        print("3. Generate Before vs. After chart (visualize.py)")
        print("4. Run full pipeline (1 → 2 → 3)")
        print("5. Exit")

        choice = input("\nPick an option (1-5): ").strip()

        if choice == "1":
            run_script("build_db.py")
        elif choice == "2":
            run_script("analyze.py")
        elif choice == "3":
            run_script("visualize.py")
        elif choice == "4":
            run_script("build_db.py")
            run_script("analyze.py")
            run_script("visualize.py")
        elif choice == "5":
            print("Done. Exiting Confound-Lab.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")

if __name__ == "__main__":
    main()