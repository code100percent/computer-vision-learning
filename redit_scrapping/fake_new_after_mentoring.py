from newspaper import Article
import requests
import os
import re
from urllib.parse import urlparse, urlencode
from bs4 import BeautifulSoup

# URL of the news article
url = "https://indianexpress.com/article/political-pulse/tejashwi-yadav-job-creation-investment-not-cost-our-schemes-sustainable-10329798/?ref=breaking_hp"

# Create an Article object
article = Article(url)

# Download and parse the article
article.download()
article.parse()

# Extract text, title
print("Title:", article.title)
print("Text:", article.text)

# Try to get the image directly from the HTML
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Look for the image in multiple ways
img_url = None

# Method 1: Look for og:image meta tag
og_image = soup.find('meta', property='og:image')
if og_image:
    img_url = og_image.get('content')

# Method 2: Look for Twitter image meta tag if og:image failed
if not img_url:
    twitter_image = soup.find('meta', property='twitter:image')
    if twitter_image:
        img_url = twitter_image.get('content')

# Method 3: Look for specific NDTV image patterns
if not img_url:
    img_tags = soup.find_all('img', {'src': re.compile(r'ndtvimg\.com.*\.(jpg|png)')})
    if img_tags:
        img_url = img_tags[0].get('src')

print("Found Image URL:", img_url or article.top_image)

# Download the top image if available
if img_url or article.top_image:
    # Use the found image URL or fall back to article.top_image
    image_url = img_url or article.top_image
    
    # Clean up the URL parameters for NDTV images
    if 'ndtvimg.com' in image_url:
        # Remove any existing parameters
        base_url = image_url.split('?')[0]
        # Add simpler parameters that are more likely to work
        params = {
            'downsize': '1200:*',
            'output-quality': '80'
        }
        image_url = f"{base_url}?{urlencode(params)}"
    try:
        # Create a directory to store downloaded images if it doesn't exist
        if not os.path.exists('downloaded_images'):
            os.makedirs('downloaded_images')
            
        # Get the filename from the URL with proper extension
        filename = os.path.basename(urlparse(article.top_image).path)
        if not filename or '.' not in filename:  # If no filename or no extension in URL
            filename = 'top_image.jpg'
            
        # Full path for saving the image
        save_path = os.path.join('downloaded_images', filename)
        
        # Add headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Referer': url,
        }
        
        # Create a session for better header handling
        session = requests.Session()
        
        # More specific headers for NDTV
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Referer': 'https://www.ndtv.com/',
            'Sec-Fetch-Dest': 'image',
            'Sec-Fetch-Mode': 'no-cors',
            'Sec-Fetch-Site': 'same-site',
            'Pragma': 'no-cache',
            'Cache-Control': 'no-cache',
        }
        
        # First visit the main article URL to get cookies
        session.get(url, headers=headers)
        
        # Now try to download the image with the session
        response = session.get(article.top_image, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Check if the response contains image data
        content_type = response.headers.get('content-type', '')
        if 'image' in content_type.lower():
            with open(save_path, 'wb') as f:
                f.write(response.content)
            print(f"Image successfully downloaded and saved as: {save_path}")
        else:
            print(f"Error: Received non-image content (Content-Type: {content_type})")
            
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image (Status code: {e.response.status_code if hasattr(e, 'response') else 'N/A'}):")
        print(f"Error details: {str(e)}")
    except Exception as e:
        print("Error saving image:", str(e))
else:
    print("No top image found in the article")

