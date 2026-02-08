import requests
from bs4 import BeautifulSoup
import re

def trace_facebook_account(username):
    # Facebook Graph API endpoint (no API key required)
    url = f"https://graph.facebook.com/v18.0/{username}?fields=id,name,profile_pic,picture,location,birthday,education,email,work,relationship_status"
    
    # Add headers to mimic browser request
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Cache-Control": "max-age=0"
    }
    
    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        
        # Extract IP from response headers if available
        ip_match = re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', str(response.headers))
        ip_address = ip_match.group(0) if ip_match else None
        
        # Extract IPv4 address from user agent string
        user_agent = headers["User-Agent"]
        ipv4_match = re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', user_agent)
        ipv4_address = ipv4_match.group(0) if ipv4_match else None
        
        # Create result dictionary with extracted info
        result = {
            "username": username,
            "id": data.get("id"),
            "name": data.get("name"),
            "profile_pic": data.get("profile_pic", {}).get("data", {}).get("url"),
            "picture": data.get("picture", {}).get("data", {}).get("url"),
            "location": data.get("location", {}).get("name") if data.get("location") else None,
            "birthday": data.get("birthday"),
            "education": [school.get("name") for school in data.get("education", [])],
            "email": data.get("email"),
            "work": [job.get("company", {}).get("name") for job in data.get("work", [])],
            "relationship_status": data.get("relationship_status"),
            "ip_address": ip_address,
            "ipv4_address": ipv4_address
        }
        
        return result
    
    except Exception as e:
        print(f"Error tracing {username}: {str(e)}")
        return None

# Example usage:
username = "facebook_username"
account_info = trace_facebook_account(username)

if account_info:
    print(f"Tracing account: {account_info['username']}")
    print(f"ID: {account_info['id']}")
    print(f"Name: {account_info['name']}")
    print(f"Location: {account_info['location']}")
    print(f"Email: {account_info['email']}")
    print(f"Work: {', '.join(account_info['work'])}")
    print(f"Education: {', '.join(account_info['education'])}")
    print(f"IP Address: {account_info['ip_address']}")
    print(f"IPv4 Address: {account_info['ipv4_address']}")
else:
    print("Failed to trace account")
