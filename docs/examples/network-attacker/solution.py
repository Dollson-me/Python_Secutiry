import logging
from ipaddress import IPv4Address

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
REGISTERED_PORTS = range(1, 1024)
LAB_TARGET = IPv4Address('192.168.56.101')
LAB_OPEN_PORTS = {22, 135, 139, 445}

def get_target():
    target = input('Enter the target IP address: ').strip()
    if not target:
        raise ValueError('Target IP address cannot be empty.')
    address = IPv4Address(target)
    if address != LAB_TARGET:
        raise ValueError('This offline simulation uses 192.168.56.101 only.')
    return address

def is_target_available(target):
    logging.info('Checking availability of target %s...', target)
    return target == LAB_TARGET

def scan_port(target, port):
    # Symulowana klasyfikacja odpowiedzi SYN-ACK (0x12).
    flags = 0x12 if target == LAB_TARGET and port in LAB_OPEN_PORTS else 0x14
    return flags == 0x12

def port_scan(target):
    open_ports = []
    logging.info('Starting port scan on %s...', target)
    for port in REGISTERED_PORTS:
        if scan_port(target, port):
            open_ports.append(port)
            logging.info('Port %d is open', port)
    logging.info('Finished scanning.')
    return open_ports

def analyze_auth_events():
    events = ['failed'] * 9 + ['successful']
    for result in events:
        logging.info('Authentication (password) %s.', result)
        if result == 'successful':
            logging.info('Success following failed attempts — investigate.')
            break

def main():
    try:
        target = get_target()
        if is_target_available(target):
            open_ports = port_scan(target)
            if 22 in open_ports:
                response = input('Analyze simulated SSH log events (y/n)? ').lower()
                if response == 'y':
                    analyze_auth_events()
        else:
            logging.warning('Target not available.')
    except ValueError as error:
        logging.error('An error occurred: %s', error)

if __name__ == '__main__':
    main()
