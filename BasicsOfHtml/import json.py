import json
import os
import pyperclip

FILE_NAME = "clipboard.json"

# Load or initialize the clipboard file
def load_clips():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    return {}

def save_clips(clips):
    with open(FILE_NAME, 'w') as file:
        json.dump(clips, file, indent=4)

# Save a new snippet
def save_snippet(clips):
    keyword = input("Enter a keyword for the snippet: ").strip()
    text = input("Enter the text snippet: ").strip()
    clips[keyword] = text
    save_clips(clips)
    print(f"Snippet saved under keyword '{keyword}'.")

# Retrieve a snippet
def retrieve_snippet(clips):
    keyword = input("Enter the keyword to retrieve the snippet: ").strip()
    snippet = clips.get(keyword)
    if snippet:
        print(f"Snippet for '{keyword}': {snippet}")
        copy_to_clipboard(snippet)
    else:
        print(f"No snippet found for keyword '{keyword}'.")

# Update a snippet
def update_snippet(clips):
    keyword = input("Enter the keyword of the snippet to update: ").strip()
    if keyword in clips:
        new_text = input("Enter the new text snippet: ").strip()
        clips[keyword] = new_text
        save_clips(clips)
        print(f"Snippet for '{keyword}' updated.")
    else:
        print(f"No snippet found for keyword '{keyword}'.")

# Delete a snippet
def delete_snippet(clips):
    keyword = input("Enter the keyword of the snippet to delete: ").strip()
    if keyword in clips:
        del clips[keyword]
        save_clips(clips)
        print(f"Snippet for '{keyword}' deleted.")
    else:
        print(f"No snippet found for keyword '{keyword}'.")

# Search snippets
def search_snippets(clips):
    query = input("Enter a keyword to search for snippets: ").strip().lower()
    results = {k: v for k, v in clips.items() if query in k.lower() or query in v.lower()}
    if results:
        print("Search results:")
        for k, v in results.items():
            print(f"{k}: {v}")
    else:
        print("No matching snippets found.")

# Copy snippet to clipboard
def copy_to_clipboard(text):
    pyperclip.copy(text)
    print("Snippet copied to clipboard.")

# Main menu
def main_menu():
    clips = load_clips()
    while True:
        print("\nMulti-Clipboard Tool")
        print("1. Save a new snippet")
        print("2. Retrieve a snippet")
        print("3. Update a snippet")
        print("4. Delete a snippet")
        print("5. Search snippets")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            save_snippet(clips)
        elif choice == '2':
            retrieve_snippet(clips)
        elif choice == '3':
            update_snippet(clips)
        elif choice == '4':
            delete_snippet(clips)
        elif choice == '5':
            search_snippets(clips)
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main_menu()
