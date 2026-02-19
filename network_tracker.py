import csv

class NetworkTracker:
    def __init__(self):
        self.devices = []
    
    def load_devices(self, csv_file):
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.devices.append(row)
    
    def find_cisco_devices(self):
        cisco_devices = [d for d in self.devices if 'cisco' in d['vendor'].lower()]
        return cisco_devices
    
    def generate_report(self):
        cisco_count = len(self.find_cisco_devices())
        total_devices = len(self.devices)
        return f"Cisco Report: {cisco_count}/{total_devices} devices are Cisco ({cisco_count/total_devices*100:.1f}%)"

# AUTO-CREATE CSV + RUN
sample_data = """vendor,ip_address,model,status
Cisco,192.168.1.1,ISR 4331,active
Juniper,192.168.1.2,EX4300,inactive
Cisco,192.168.1.3,Catalyst 9300,active
Arista,192.168.1.4,7050,inactive"""

with open('devices.csv', 'w') as f:
    f.write(sample_data)

tracker = NetworkTracker()
tracker.load_devices('devices.csv')
print("SUCCESS!")
print(tracker.generate_report())
