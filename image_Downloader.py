import requests
import os
import time

urls = [
    "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?q=80&w=452&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
    "https://images.unsplash.com/photo-1744872665943-fd335d371059?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxmZWF0dXJlZC1waG90b3MtZmVlZHw3fHx8ZW58MHx8fHx8",
    "https://images.unsplash.com/photo-1750810977337-43176811e758?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxmZWF0dXJlZC1waG90b3MtZmVlZHw2fHx8ZW58MHx8fHx8",
    "https://plus.unsplash.com/premium_photo-1759793983996-96f9b8caa21a?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxmZWF0dXJlZC1waG90b3MtZmVlZHwyMXx8fGVufDB8fHx8fA%3D%3D", "https://images.unsplash.com/photo-1757862351704-b40fbac351a5?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxmZWF0dXJlZC1waG90b3MtZmVlZHwyMnx8fGVufDB8fHx8fA%3D%3D"
]

# filename = "sample.jpg"
new_folder = "images"

# Create folder if it doesn't exist
folder_path = os.path.join(os.getcwd(), new_folder)
if not os.path.exists(folder_path):
    os.makedirs(folder_path)
    print("Folder created:", folder_path)
    
else:
    print("Folder already exists:", folder_path)

print("Waiting for 2 seconds...")
print("Images will be downloaded shortly.")
time.sleep(2)

# Download images
# Loop through the list of URLs and download each image
for i, url in enumerate(urls):
    filename = f"sample_{i}.jpg"
    response = requests.get(url)
    # Add error handling for the request
    try:
        if response.status_code == 200:
            # Save the image to the specified folder
            with open(os.path.join(folder_path, filename), "wb") as file:
                file.write(response.content)
                print("Image downloaded successfully.")    
        else:
            print(f"Failed to download image from {url}. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred while downloading image from {url}. Error: {e}")  
