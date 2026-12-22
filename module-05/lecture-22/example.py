servers = {"web": 65, "api": 85, "db": 95}
for host, cpu in servers.items():
    if cpu >= 90:
        print(host, cpu)
