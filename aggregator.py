import requests
import json

def load_api_key():
    """Loads the API key from the .env file."""
    try:
        with open('.env', 'r') as f:
            for line in f:
                if line.startswith('ABUSEIPDB_API_KEY='):
                    return line.strip().split('=')[1]
    except FileNotFoundError:
        print("Error: .env file not found.")
        return None

# --- NEW FUNCTION TO SAVE THE IPs TO A FILE ---
def save_blacklist_to_file(ip_addresses, filename="blacklist.txt"):
    """Saves a set of IP addresses to a file, one IP per line."""
    print(f"\n💾 Saving {len(ip_addresses)} unique IP addresses to {filename}...")
    with open(filename, 'w') as f:
        for ip in sorted(list(ip_addresses)): # Sort the IPs for a clean list
            f.write(ip + '\n')
    print(f"✅ Blacklist saved successfully.")


def fetch_blacklist_from_abuseipdb(api_key):
    """
    Fetches the blacklist from AbuseIPDB API and extracts IP addresses.
    """
    url = 'https://api.abuseipdb.com/api/v2/blacklist'
    headers = {
        'Accept': 'application/json',
        'Key': api_key
    }
    params = {
        'limit': 100
    }
    
    # --- MODIFICATION: Use a set to store unique IPs ---
    unique_ips = set()

    print("🔍 Fetching data from AbuseIPDB...")
    try:
        response = requests.get(url=url, headers=headers, params=params)
        response.raise_for_status()
        json_data = response.json()

        # --- MODIFICATION: Loop through the data and extract IPs ---
        # The actual data is nested under the 'data' key
        for report in json_data['data']:
            unique_ips.add(report['ipAddress'])
        
        print(f"✅ Found {len(unique_ips)} unique IP addresses.")
        return unique_ips

    except requests.exceptions.RequestException as e:
        print(f"❌ An error occurred: {e}")
        return None

if __name__ == "__main__":
    api_key = load_api_key()
    if api_key:
        blacklist = fetch_blacklist_from_abuseipdb(api_key)
        if blacklist:
            save_blacklist_to_file(blacklist)