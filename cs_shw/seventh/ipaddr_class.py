# Function to determine the class of the IP address
def find_ip_class(ip_address):
    # Split the IP address into its components (octets)
    octets = ip_address.split(".")
    
    # Convert the first octet to an integer
    first_octet = int(octets[0])
    
    # Determine the class based on the first octet
    if 0 <= first_octet <= 127:
        return "Class A"
    elif 128 <= first_octet <= 191:
        return "Class B"
    elif 192 <= first_octet <= 223:
        return "Class C"
    elif 224 <= first_octet <= 239:
        return "Class D (Multicast)"
    elif 240 <= first_octet <= 255:
        return "Class E (Experimental)"
    else:
        return "Invalid IP address"

# Example usage
ip_address = input("Enter an IP address: ")
ip_class = find_ip_class(ip_address)
print("The IP address", ip_address, "belongs to", ip_class)
