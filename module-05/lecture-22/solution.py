servers = {"web": 65, "api": 85, "db": 95}
for host, cpu in servers.items():
    if cpu >= 80:
        print(host, cpu)
