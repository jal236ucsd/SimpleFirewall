from scapy.all import IP, TCP, UDP, ICMP

def packet_parser(x):
    
    if not x.haslayer(IP):
        return None

    info = {
        "src_ip" : x[IP].src,
        "dst_ip" : x[IP].dst
        }

    if x.haslayer(TCP):
        info["protocol"] = "TCP"
        info["src_port"] = x[TCP].sport 
        info["dst_port"] = x[TCP].dport 
    elif x.haslayer(UDP):
        info["protocol"] = "UDP"
        info["src_port"] = x[UDP].sport 
        info["dst_port"] = x[UDP].dport
    elif x.haslayer(ICMP):
        info["protocol"] = "ICMP"
        info["src_port"] = None
        info["dst_port"] = None
        
    else:
        return None

    return info

    
        


