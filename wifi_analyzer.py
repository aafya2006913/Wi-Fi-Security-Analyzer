import subprocess
import platform
import re

def get_wifi_info_windows():
    try:
        result = subprocess.check_output("netsh wlan show interfaces", shell=True, text=True, errors="ignore")
        ssid = re.search(r"^\s*SSID\s*:\s*(.+)$", result, re.MULTILINE)
        bssid = re.search(r"^\s*BSSID\s*:\s*(.+)$", result, re.MULTILINE)
        radio = re.search(r"^\s*Radio type\s*:\s*(.+)$", result, re.MULTILINE)
        auth = re.search(r"^\s*Authentication\s*:\s*(.+)$", result, re.MULTILINE)
        cipher = re.search(r"^\s*Cipher\s*:\s*(.+)$", result, re.MULTILINE)
        signal = re.search(r"^\s*Signal\s*:\s*(.+)$", result, re.MULTILINE)

        wifi_data = {
            "SSID": ssid.group(1).strip() if ssid else "Not Found",
            "BSSID": bssid.group(1).strip() if bssid else "Not Found",
            "Radio Type": radio.group(1).strip() if radio else "Not Found",
            "Authentication": auth.group(1).strip() if auth else "Not Found",
            "Cipher": cipher.group(1).strip() if cipher else "Not Found",
            "Signal": signal.group(1).strip() if signal else "Not Found",
        }
        return wifi_data
    except Exception as e:
        return {"Error": str(e)}

def security_rating(auth):
    auth = auth.lower()
    if "wpa3" in auth:
        return "Excellent (WPA3)"
    elif "wpa2" in auth:
        return "Good (WPA2)"
    elif "wpa" in auth:
        return "Medium (WPA)"
    elif "wep" in auth:
        return "Weak (WEP - Not Recommended)"
    elif "open" in auth:
        return "Very Weak (Open Network)"
    else:
        return "Unknown"

def show_report(data):
    print("\n==============================")
    print("   Wi-Fi Security Analyzer")
    print("==============================\n")

    if "Error" in data:
        print("Error:", data["Error"])
        return

    for key, value in data.items():
        print(f"{key}: {value}")

    print("\n------------------------------")
    print("Security Analysis Report")
    print("------------------------------")

    rating = security_rating(data.get("Authentication", ""))
    print("Security Level:", rating)

    if "Open" in data.get("Authentication", ""):
        print("\n⚠ Warning: This is an open network. Your data may be visible to attackers.")
    elif "WEP" in data.get("Authentication", ""):
        print("\n⚠ Warning: WEP encryption is outdated and can be cracked easily.")
    elif "WPA" in data.get("Authentication", "") and "WPA2" not in data.get("Authentication", "") and "WPA3" not in data.get("Authentication", ""):
        print("\n⚠ Warning: WPA is weaker compared to WPA2/WPA3.")
    else:
        print("\n✅ Your Wi-Fi security looks safe based on encryption type.")

    print("\n==============================\n")

def main():
    os_name = platform.system()

    if os_name == "Windows":
        data = get_wifi_info_windows()
        show_report(data)
    else:
        print("This tool currently supports only Windows (netsh wlan command).")

if __name__ == "__main__":
    main()
