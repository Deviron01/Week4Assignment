import os

def file_read_write_challenge():
    """Read a file and write a modified version to a new file"""
    try:
        # Get input filename from user
        input_filename = input("Enter the input filename: ")
        
        # Check if file exists
        if not os.path.exists(input_filename):
            raise FileNotFoundError(f"The file '{input_filename}' does not exist.")
        
        # Check if file is readable
        if not os.access(input_filename, os.R_OK):
            raise PermissionError(f"You don't have permission to read '{input_filename}'.")
        
        # Read the file content
        with open(input_filename, 'r') as file:
            content = file.read()
        
        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()
        
        # Create output filename
        name, ext = os.path.splitext(input_filename)
        output_filename = f"{name}_modified{ext}"
        
        # Write modified content to new file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        
        print(f"File successfully processed. Modified content saved to '{output_filename}'")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except PermissionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def error_handling_lab():
    """Ask user for filename and handle errors"""
    try:
        filename = input("Enter a filename to read: ")
        
        # Check if file exists
        if not os.path.exists(filename):
            raise FileNotFoundError(f"The file '{filename}' does not exist.")
        
        # Check if file is readable
        if not os.access(filename, os.R_OK):
            raise PermissionError(f"You don't have permission to read '{filename}'.")
        
        # Read and display file content
        with open(filename, 'r') as file:
            content = file.read()
            print("\nFile content:")
            print("-------------")
            print(content)
            
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except PermissionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def main():
    """Main function to run the assignment solutions"""
    print("File Handling and Exception Handling Assignment")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. File Read & Write Challenge")
        print("2. Error Handling Lab")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == '1':
            file_read_write_challenge()
        elif choice == '2':
            error_handling_lab()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
