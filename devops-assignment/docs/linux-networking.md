# Linux and Networking Notes

## Useful Linux commands

| Check | Command | What it shows |
|---|---|---|
| CPU/load | `top` or `uptime` | CPU activity and system load |
| Memory | `free -h` | Used and available RAM |
| Disk | `df -h` | Filesystem disk usage |
| Processes | `ps aux` | Running processes |
| Listening ports | `ss -tulnp` | TCP/UDP listening sockets and processes |
| Interfaces/IP | `ip addr` | Network interfaces and IP addresses |
| Routes | `ip route` | Routing table and default gateway |
| App logs | `docker logs -f devops-assignment` | Container application output |

## Networking concepts

- **127.0.0.1:** Loopback address. The service is reachable only from the same host/network namespace.
- **0.0.0.0:** Bind/listen on all available IPv4 interfaces. The Flask app uses this inside the container so Docker port publishing can reach it.
- **Private IP:** Used for communication inside private networks, such as a VPC.
- **Public IP:** Routable on the internet, subject to routing and firewall/security rules.
- **Host port vs container port:** In `-p 8080:5000`, host port `8080` forwards traffic to container port `5000`.
- **TCP:** Connection-oriented transport protocol that provides ordered, reliable delivery.
- **HTTP:** Application protocol commonly used by browsers and APIs over TCP (typically port 80; HTTPS typically uses 443).
- **AWS Security Groups:** Stateful virtual firewalls attached to AWS resources. Inbound and outbound rules control allowed traffic.

## Troubleshooting sequence

1. Check the process and resource usage with `top`, `free -h` and `df -h`.
2. Check whether the app is listening with `ss -tulnp`.
3. Check interface addresses and routes using `ip addr` and `ip route`.
4. Check application/container output using `docker logs`.
5. Test locally with `curl http://127.0.0.1:5000/health`.
6. If remote access fails, verify host port publishing, routing and firewall/Security Group rules.
