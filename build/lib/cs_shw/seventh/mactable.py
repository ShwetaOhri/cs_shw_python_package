# MAC address table (empty initially)
mac_table = {}
def switch_simulation(source_mac, dest_mac, port):
    print("Packet received from MAC:", source_mac, "on Port:", port)
    if source_mac not in mac_table:
        mac_table[source_mac] = port
        print("Learning: Added", source_mac, "to the MAC table on Port", port)
# Forwarding phase: Check if destination MAC is in the MAC table
    if dest_mac in mac_table:
        print("Forwarding: Destination MAC", dest_mac, "found on Port", mac_table[dest_mac])
        print("Packet forwarded to Port", mac_table[dest_mac])
    else:
        print("Broadcasting: Destination MAC", dest_mac, "not found, broadcasting to all ports except Port", port)
    print("Current MAC Table:", mac_table)
    print("------------------------------------------")
# Example usage
switch_simulation("AA:BB:CC:DD:EE:01", "AA:BB:CC:DD:EE:02", 1)
switch_simulation("AA:BB:CC:DD:EE:02", "AA:BB:CC:DD:EE:01", 2)
switch_simulation("AA:BB:CC:DD:EE:03", "AA:BB:CC:DD:EE:02", 3)
    
