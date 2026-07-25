import datetime
import time


end_time = datetime.datetime(2026,7,14 , 23, 59)
site_block = ["www.facebook.com","www.fast.com"]
hosts_path = "C:/Windows/System32/drivers/etc/hosts"
redirect = "127.0.0.1"

while True:
    if datetime.datetime.now() < end_time:
        print("Starting blocking")
        with open(hosts_path, 'r+') as host_file:
            content = host_file.read()
            for website in site_block:
                if website not in content:
                   host_file.write(redirect + " " + website + "\n")
                else:
                 pass 
    else:
        with open(hosts_path, 'r+') as host_file:
            content = host_file.readlines()
            print("Unblocking websites")
            host_file.seek(0)
            for line in content:
                if not any(website in line for website in site_block):
                   host_file.write(line)
                   
            host_file.truncate()
            time.sleep(5)
