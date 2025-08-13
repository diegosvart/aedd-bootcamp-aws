import os
import re

def clean_icons_from_file(file_path):
    """
    Remove emoji and decorative icons from markdown files
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove emoji patterns (Unicode ranges for emojis)
        emoji_pattern = re.compile(
            "["
            "\U0001F600-\U0001F64F"  # emoticons
            "\U0001F300-\U0001F5FF"  # symbols & pictographs
            "\U0001F680-\U0001F6FF"  # transport & map symbols
            "\U0001F1E0-\U0001F1FF"  # flags
            "\U00002702-\U000027B0"  # dingbats
            "\U000024C2-\U0001F251"  # enclosed characters
            "]+", flags=re.UNICODE
        )
        
        # Common icon patterns used in the files
        icon_patterns = [
            r'🎯', r'⏱️', r'📋', r'📖', r'🖼️', r'📝', r'🛠️',
            r'📚', r'🏗️', r'🔧', r'☁️', r'🖥️', r'💾', r'🌐',
            r'🛡️', r'🔒', r'💰', r'🚀', r'📊', r'💡', r'🔄',
            r'📤', r'✅', r'🎊', r'🌟', r'🎉', r'📈', r'🏆',
            r'📁', r'⚠️', r'🔍', r'📄', r'🎓', r'📋'
        ]
        
        cleaned_content = content
        
        # Remove specific icon patterns
        for pattern in icon_patterns:
            cleaned_content = re.sub(pattern + r'\s*', '', cleaned_content)
        
        # Remove any remaining emojis
        cleaned_content = emoji_pattern.sub('', cleaned_content)
        
        # Clean up extra whitespace
        cleaned_content = re.sub(r'\n\s*\n\s*\n', '\n\n', cleaned_content)
        
        if content != cleaned_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(cleaned_content)
            return True
        return False
        
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def clean_bootcamp_files():
    """
    Clean all markdown files in the bootcamp directory
    """
    bootcamp_dir = "bootcamp"
    files_cleaned = 0
    
    if not os.path.exists(bootcamp_dir):
        print(f"Directory {bootcamp_dir} not found")
        return
    
    for root, dirs, files in os.walk(bootcamp_dir):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                if clean_icons_from_file(file_path):
                    files_cleaned += 1
                    print(f"Cleaned: {file_path}")
    
    # Also clean main README
    if os.path.exists('README.MD'):
        if clean_icons_from_file('README.MD'):
            files_cleaned += 1
            print("Cleaned: README.MD")
    
    print(f"\nTotal files cleaned: {files_cleaned}")

if __name__ == "__main__":
    clean_bootcamp_files()
