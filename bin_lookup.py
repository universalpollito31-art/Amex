import requests
import concurrent.futures
from config import API_ENDPOINTS

def fetch_bin_info(card_number):
    def request_api(api_base_url):
        try:
            response = requests.get(f"{api_base_url}/{card_number.replace(' ', '')[:6]}")
            if response.status_code == 429:
                return None
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            return None
    
    with concurrent.futures.ThreadPoolExecutor() as executor:
        results = list(executor.map(request_api, API_ENDPOINTS))
    
    for api_data in results:
        if api_data:
            country_name = api_data.get('country', {}).get('name', None)
            country_flag = api_data.get('country', {}).get('emoji', None)
            bank_name = api_data.get('bank', {}).get('name', None)
            scheme = api_data.get('scheme', None)
            three_d_secure = api_data.get('threeDSecureSupport', False)

            if not (country_name and country_flag and bank_name and scheme) or bank_name.lower() == "unknown":
                continue

            return {
                'scheme': scheme,
                'bank': bank_name,
                'country': f"{country_name} {country_flag}",
                'three_d_secure': three_d_secure
            }
    
    return None