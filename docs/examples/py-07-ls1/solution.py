import re
import os
from datetime import datetime

def arp_table_extraction(text=None):
    if text is None:
        text = os.popen('arp -a').read()
    addresses = {}
    for line in text.splitlines():
        found = re.search(r'(\d+\.\d+\.\d+\.\d+)\s+((?:[0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2})', line)
        if found:
            ip, mac = found.groups()
            mac = mac.lower().replace(':', '-')
            if mac != 'ff-ff-ff-ff-ff-ff':
                addresses[ip] = mac
    return addresses

def create_log(message):
    with open('log.txt', 'a', encoding='utf-8') as log:
        log.write(message + '\nDate: {}\n'.format(datetime.now()))

def identify_duplication(addresses):
    tmp_mac_lst = []
    for mac in addresses.values():
        if mac in tmp_mac_lst:
            message = 'Arp Spoofed!\nThe address is:' + mac
            print(message)
            create_log(message)
        tmp_mac_lst.append(mac)

if __name__ == '__main__':
    sample = '10.0.0.1 08-00-27-1b-40-96 dynamic\n10.0.0.10 08-00-27-1b-40-96 dynamic'
    identify_duplication(arp_table_extraction(sample))
