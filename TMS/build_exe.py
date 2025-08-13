import PyInstaller.__main__
import os
import sys

def build_executable():
    # Get the directory of the current script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the main script (now tms.py)
    main_script = os.path.join(current_dir, "tms.py")
    
    # Check if the main script exists
    if not os.path.exists(main_script):
        print(f"ERROR: Main script not found at: {main_script}")
        print("Please make sure 'tms.py' is in the same directory as this script.")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print(f"Building executable from: {main_script}")
    
    # Check for data files
    data_files = []
    for file in os.listdir(current_dir):
        if file.endswith('.json'):
            data_files.append(f"{file};.")
    
    # Build PyInstaller command
    cmd = [
        main_script,
        '--name=TMS',
        '--onefile',
        '--windowed',
        '--clean',
        '--noconfirm'
    ]
    
    # Add data files if any exist
    if data_files:
        for data_file in data_files:
            cmd.append(f'--add-data={data_file}')
    
    # Run PyInstaller
    print("Running PyInstaller with command:")
    print(" ".join(cmd))
    PyInstaller.__main__.run(cmd)
    print("Build completed successfully!")

if __name__ == "__main__":
    build_executable()